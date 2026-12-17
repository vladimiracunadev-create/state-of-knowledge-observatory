import copy,csv,io,json,tempfile,unittest
from datetime import date
from pathlib import Path
from observatory import cli
from scripts.refresh_inventory import fetch

DAY=date(2026,12,17)
BASE=cli.load_base(cli.ROOT/"data")
PROFILE=cli.read(cli.ROOT/"examples/profile.json")

def opportunity(**updates):
    o=dict(id="T1",title="Prueba",kind="job",organization="Entidad prueba",source_url="https://www.empleospublicos.cl/",observed_on="2026-12-17",deadline="2026-12-20",verification="verified",status="identified",tags=["datos","sql"],requirements="Revisar bases",blocking_requirements="",next_action="Revisión humana")
    o.update(updates);return o

class ObservatoryTests(unittest.TestCase):
    def rank(self,**kwargs):
        return cli.recommend(opportunity(**kwargs),BASE["capabilities"],PROFILE,DAY)
    def test_base(self):
        cli.validate_base(BASE)
        self.assertEqual(len(BASE["github-inventory"]["repositories"]),78)
        self.assertEqual(len(BASE["preliminary"]),5)
    def test_eligible(self):
        r=self.rank();self.assertTrue(r["eligible_for_review"]);self.assertEqual(r["score"],100);self.assertTrue(r["matched"])
    def test_unverified(self):
        self.assertFalse(self.rank(verification="unverified")["eligible_for_review"])
    def test_deadline(self):
        self.assertIn("plazo vencido",self.rank(deadline="2026-12-16")["reasons"])
    def test_today(self):
        self.assertTrue(self.rank(deadline="2026-12-17")["eligible_for_review"])
    def test_missing_deadline(self):
        self.assertFalse(self.rank(deadline="")["eligible_for_review"])
    def test_service_without_deadline(self):
        self.assertTrue(self.rank(kind="service",deadline="")["eligible_for_review"])
    def test_blocking(self):
        self.assertFalse(self.rank(blocking_requirements="No acredita título")["eligible_for_review"])
    def test_stale(self):
        self.assertFalse(self.rank(observed_on="2026-11-01")["eligible_for_review"])
    def test_closed(self):
        self.assertFalse(self.rank(status="closed")["eligible_for_review"])
    def test_future(self):
        self.assertFalse(self.rank(observed_on="2026-12-18")["eligible_for_review"])
    def test_missing_tags(self):
        self.assertEqual(self.rank(tags=[])["score"],0);self.assertFalse(self.rank(tags=[])["eligible_for_review"])
    def test_partial(self):
        r=self.rank(tags=["datos","unmatched"]);self.assertLess(r["score"],100);self.assertIn("unmatched",r["gaps"])
    def test_bad_url(self):
        with self.assertRaises(ValueError): self.rank(source_url="javascript:alert(1)")
    def test_demo_never_verified(self):
        with self.assertRaises(ValueError): self.rank(source_url="https://example.org/")
    def test_block_status(self):
        with self.assertRaises(ValueError): self.rank(status="applied",verification="unverified")
    def test_bad_reference(self):
        b=copy.deepcopy(BASE);b["capabilities"][0]["repositories"].append("nonexistent")
        with self.assertRaises(ValueError):cli.validate_base(b)
    def test_hypothesis_not_reviewed(self):
        b=copy.deepcopy(BASE);b["knowledge"][-1]["review"]="documentary"
        with self.assertRaises(ValueError):cli.validate_base(b)
    def test_html_escape(self):
        r=cli.build_report(BASE,PROFILE,[opportunity(title="<script>evil</script>")],DAY)
        page=cli.render(r);self.assertNotIn("<script>evil</script>",page);self.assertIn("&lt;script&gt;",page)
    def test_duplicate(self):
        with self.assertRaises(ValueError): cli.build_report(BASE,PROFILE,[opportunity(),opportunity()],DAY)
    def test_order(self):
        r=cli.build_report(BASE,PROFILE,[opportunity(id="blocked",verification="unverified"),opportunity(id="ready",tags=["unknown"])],DAY)
        self.assertEqual(r["opportunities"][0]["id"],"ready")
    def test_init_preserves(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);cli.init(p);(p/"profile.json").write_text("custom");cli.init(p);self.assertEqual((p/"profile.json").read_text(),"custom")
    def test_import_conflict(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);dest=p/"opportunities.json";cli.write(dest,[])
            f=p/"input.csv"
            def data(title):
                with f.open("w",newline="",encoding="utf-8") as stream:
                    writer=csv.DictWriter(stream,fieldnames=cli.FIELDS);writer.writeheader();writer.writerow(opportunity(title=title,tags="datos;sql"))
            data("uno");self.assertEqual(cli.ingest(f,dest),1);self.assertEqual(cli.ingest(f,dest),1)
            data("dos")
            with self.assertRaises(ValueError):cli.ingest(f,dest)
            self.assertEqual(cli.read(dest)[0]["title"],"uno")
    def test_diff(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t);a=p/"a.json";b=p/"b.json"
            cli.write(a,{"repositories":[{"id":"a"},{"id":"b","x":1}]})
            cli.write(b,{"repositories":[{"id":"b","x":2},{"id":"c"}]})
            self.assertEqual(cli.diff(a,b),{"added":["c"],"removed":["a"],"changed":["b"]})
    def test_refresh_mock(self):
        row={"fork":False,"private":False,"owner":{"login":"demo"},"name":"repo","full_name":"demo/repo","html_url":"https://github.com/demo/repo","default_branch":"main","archived":False}
        excluded=dict(row,fork=True,name="fork")
        def get(req,timeout):return io.BytesIO(json.dumps([row,excluded]).encode())
        self.assertEqual(len(fetch("demo",get)["repositories"]),1)

if __name__=="__main__":unittest.main()
