import hashlib
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_paper_identity(rows: list[dict]) -> str:
    keys = (
        "paper",
        "paper_url",
        "short_title",
        "short_form",
        "full_title",
        "zenodo",
        "support_bundle",
        "current_version",
        "support_bundle_tag",
        "support_bundle_sha256",
    )
    compact = [{key: row.get(key) for key in keys} for row in rows]
    payload = json.dumps(
        compact, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode()
    return sha256_bytes(payload)


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.json_ld = []
        self._json_buffer = None
        self.has_skip_link = False
        self.has_main_target = False

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "a":
            href = attr.get("href")
            if href:
                self.links.append(href)
            if "skip-link" in attr.get("class", "").split() and href == "#main-content":
                self.has_skip_link = True
        if tag == "main" and attr.get("id") == "main-content":
            self.has_main_target = True
        if tag == "script" and attr.get("type") == "application/ld+json":
            self._json_buffer = []

    def handle_data(self, data):
        if self._json_buffer is not None:
            self._json_buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json_buffer is not None:
            self.json_ld.append("".join(self._json_buffer))
            self._json_buffer = None


class EvidenceMonitorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / "data/evidence-monitor.json").read_text())

    def test_program_hierarchy_is_exact(self):
        program = self.data["program"]
        self.assertEqual(program["program_id"], "BOUND_OR_UNBOUND_EVIDENCE_PROGRAM")
        self.assertEqual(program["name"], "Bound-or-Unbound Evidence Program")
        branches = [
            (row["branch_field"], row["boundedness"])
            for row in program["equal_scientific_branches"]
        ]
        self.assertEqual(
            branches,
            [
                ("schwarzschild", "bound"),
                ("kerr", "bound"),
                ("unbounded_universe", "unbound"),
            ],
        )
        container = program["operational_governance_container"]
        self.assertEqual(container["project_id"], "io_foundational_generating_principle_research")
        self.assertIn("not a fourth scientific branch", container["role_boundary"])
        self.assertEqual(program["selector_posture"], "optional_non_primary")
        self.assertEqual(
            program["gr_qm_crosscheck"]["lifecycle"], "always_running_crosscheck"
        )

    def test_current_surface_has_complete_separate_doctrine_fields(self):
        records = self.data["records"]
        self.assertEqual(len(records), 20)
        branches = {"schwarzschild", "kerr", "unbounded_universe"}
        evidence_fields = {
            "direction",
            "strength",
            "basis",
            "data_lineage",
            "independence_group",
            "selector_status",
        }
        debt = 0
        for record in records:
            self.assertEqual(set(record["per_branch_validity"]), branches)
            self.assertTrue(evidence_fields.issubset(record["evidential_assessment"]))
            self.assertIn(
                record["evidential_assessment"]["direction"],
                {"bound", "unbound", "neutral", "indeterminate"},
            )
            self.assertIn(
                record["evidential_assessment"]["selector_status"],
                {"nonselector", "selector"},
            )
            self.assertTrue(record["qm_gr_map_triage"]["classification"])
            self.assertRegex(record["source_sha256"], r"^[0-9a-f]{64}$")
            for branch in record["per_branch_validity"].values():
                if branch["value"] == "UNTESTED":
                    debt += 1
                    self.assertTrue(branch.get("named_obstruction"))
                    self.assertTrue(branch.get("resolution_route"))
        self.assertEqual(debt, 11)
        self.assertEqual(self.data["summary"]["compatibility_debt_cells"], debt)

    def test_governed_full_corpus_assessment_is_separate_from_register(self):
        self.assertEqual(
            self.data["overall"]["status"],
            "governed_qualitative_assessment_available",
        )
        self.assertEqual(
            self.data["overall"]["display"],
            "No current empirical direction is assigned. Q423, Q373 and Paper 36 remain scoped comparisons.",
        )
        self.assertEqual(self.data["overall"]["direction"], "indeterminate")
        self.assertEqual(self.data["overall"]["strength"], "none")
        self.assertEqual(self.data["overall"]["selector_status"], "nonselector")
        self.assertEqual(
            self.data["summary"]["evidential_direction_counts"],
            {"indeterminate": 12, "neutral": 8},
        )
        self.assertIn("Never add Schwarzschild and Kerr", self.data["semantics"]["aggregation_rule"])
        self.assertIn("separate layers", self.data["semantics"]["layer_rule"])
        assessment = self.data["directional_assessment"]
        self.assertEqual(
            assessment["empirical"]["driver"], "No eligible empirical directional driver"
        )
        self.assertEqual(
            assessment["structural_economy"]["driver"],
            "S0=P1_BOUND_COSMOLOGICAL_CHASSIS",
        )
        self.assertEqual(
            assessment["structural_economy"]["independent_parent_groups"], 1
        )
        self.assertFalse(
            assessment["structural_economy"]["arithmetic_combination_with_empirical"]
        )
        for record in self.data["records"]:
            basis = record["evidential_assessment"]["basis"].lower()
            if record["evidential_assessment"]["direction"] == "indeterminate":
                self.assertTrue("no sourced" in basis or "supplies no" in basis)

    def test_full_inventory_dependence_exclusions_and_sensitivity(self):
        inventory = self.data["full_evidential_inventory"]
        self.assertEqual(len(inventory), 33)
        by_id = {row["evidence_id"]: row for row in inventory}
        self.assertEqual(
            by_id["INV-07"]["aggregate_treatment"],
            "EXCLUDED_MIXED_AND_NO_TOPOLOGY_MAP",
        )
        self.assertEqual(by_id["INV-07"]["direction"], "indeterminate")
        self.assertEqual(by_id["INV-09"]["direction"], "indeterminate")
        self.assertEqual(self.data["directional_assessment"]["empirical"]["supporting_groups"], [])
        self.assertIn("specified Kerr stack", by_id["INV-07"]["limitations"])
        self.assertEqual(
            by_id["INV-04"]["aggregate_treatment"],
            "DISPLAYED_DEPENDENT_CHILD_NO_EMPIRICAL_VOTE",
        )
        self.assertIn("M_U cancels", by_id["INV-04"]["limitations"])
        self.assertIn("Current P3 keeps M_U > 0 symbolic", by_id["INV-04"]["limitations"])
        self.assertIn("archived Paper 1 input M_U = 4.50e53 kg", by_id["INV-04"]["limitations"])
        self.assertEqual(
            by_id["INV-28"]["aggregate_treatment"],
            "EXCLUDED_COMPATIBILITY_IS_NOT_EVIDENCE",
        )
        root = self.data["dependency_hierarchy"]["structural_parent"]
        self.assertEqual(root["dependency_group"], "S0=P1_BOUND_COSMOLOGICAL_CHASSIS")
        self.assertEqual(len(root["subgroups"]), 6)
        self.assertIn("S0.6_PAPER36_TORSION_DIRAC_NEUTRINO", root["subgroups"])
        self.assertEqual(by_id["INV-29"]["aggregate_treatment"], "INCLUDED_STRUCTURAL_SUBGROUP_ONLY")
        self.assertEqual(by_id["INV-30"]["direction"], "neutral")
        self.assertIn("primary–lensing cross-covariance", by_id["INV-30"]["discriminating_rationale"])
        self.assertIn("NuFIT 5.3 oscillation projections", by_id["INV-30"]["discriminating_rationale"])
        self.assertEqual(self.data["program"]["published_paper_count"], 36)
        sensitivity = self.data["directional_assessment"]["sensitivity_audit"]
        self.assertGreaterEqual(len(sensitivity), 4)
        self.assertTrue(any(
            "theoretical" in row["perturbation"].lower()
            for row in sensitivity
        ))

    def test_completed_checks_retain_exact_three_debts(self):
        checks = self.data["compatibility_checks"]
        self.assertEqual(len(checks), 3)
        self.assertEqual({row["outcome"] for row in checks}, {"RETAIN_UNTESTED"})
        self.assertEqual(self.data["summary"]["compatibility_checks_completed"], 3)
        self.assertEqual(self.data["summary"]["compatibility_cells_promoted"], 0)
        self.assertEqual(
            {row["cell_id"] for row in checks},
            {
                "IO_MODEL_INDEPENDENT_HORIZON_INTERIOR_CLASSIFICATION_NONCATEGORICITY_2026_07_30::schwarzschild",
                "Q243_PAPER1_KERR_HORIZON_LOCAL_SPECTRAL_THEOREM_SCHEMA_V6_WRAPPER_2026_07_09::schwarzschild",
                "Q243_PAPER1_KERR_HORIZON_LOCAL_SPECTRAL_THEOREM_SCHEMA_V6_WRAPPER_2026_07_09::unbounded_universe",
            },
        )

    def test_authority_hashes_are_present(self):
        authority = self.data["authorities"]["initial_qualitative_assessment"]
        self.assertEqual(authority["record_id"], "IO_THREE_BRANCH_FULL_EVIDENCE_REASSESSMENT_2026_12_02")
        self.assertEqual(authority["sha256"], self.data["directional_assessment"]["assessment_source_sha256"])
        self.assertEqual(self.data["overall"]["record_ids"], [authority["record_id"]])
        for authority in self.data["authorities"].values():
            self.assertRegex(authority["sha256"], r"^[0-9a-f]{64}$")

    def test_timestamp_metadata_is_not_a_projection_coverage_cutoff(self):
        self.assertEqual(self.data["schema_version"], "IO_PUBLIC_EVIDENCE_MONITOR_v3")
        self.assertNotIn("generated_from_authoritative_records_through", self.data)
        basis = self.data["projection_basis"]
        self.assertEqual(basis["membership_source"], "mcp_current_status_projection")
        self.assertIn("No per-record timestamp", basis["coverage_semantics"])

        timestamps = self.data["authority_timestamps"]
        self.assertRegex(timestamps["program_registry_updated_at"], r"^2026-12-0[23]T")
        declared = [
            row["source_record_timestamps"]["updated_utc"]
            for row in self.data["records"] if row["source_record_timestamps"]["updated_utc"]
        ]
        self.assertEqual(timestamps["latest_declared_per_record_updated_utc"], max(declared))
        self.assertEqual(timestamps["records_with_declared_updated_utc"], len(declared))
        self.assertEqual(timestamps["records_without_declared_updated_utc"], len(self.data["records"]) - len(declared))
        self.assertIn("not a projection-coverage cutoff", timestamps["per_record_updated_utc_scope"])

        later_missing_id = (
            "IO_EMPIRICAL_MATTER_AND_GRAVITATING_RESIDUAL_EXISTENCE_"
            "DISPOSITION_CC037_JOB1_2026_08_18"
        )
        self.assertIn(
            later_missing_id,
            timestamps["records_without_declared_updated_utc_ids"],
        )
        later_record = next(
            record for record in self.data["records"]
            if record["canonical_id"] == later_missing_id
        )
        self.assertEqual(
            later_record["source_record_timestamps"]["created_utc"],
            "2026-08-18T16:00:00Z",
        )
        self.assertIsNone(later_record["source_record_timestamps"]["updated_utc"])

        ui = (ROOT / "assets/js/evidence-monitor.js").read_text()
        self.assertNotIn("records current through", ui)
        self.assertIn("Latest declared per-record", ui)
        self.assertIn("records without a declared update time", ui)
        page = (ROOT / "evidence-monitor.html").read_text()
        self.assertIn(
            'assets/js/evidence-monitor.js?v=20261202', page
        )


class PreservationTests(unittest.TestCase):
    def test_all_paper_identities_urls_releases_and_hashes_are_preserved(self):
        papers = json.loads((ROOT / "data/papers.json").read_text())
        self.assertEqual(len(papers), 36)
        self.assertEqual(
            canonical_paper_identity(papers[:35]),
            "b902858d37b202991c68ef6b8dbf0f0fa58cf2d0098a315ae67df88e2a6da2f3",
        )
        for number, paper in enumerate(papers, start=1):
            self.assertEqual(paper["paper"], number)
            self.assertEqual(paper["paper_url"], f"papers/paper-{number:02d}.html")
            self.assertTrue((ROOT / paper["paper_url"]).is_file())
            self.assertTrue(paper["short_form"].startswith(f"Paper {number} "))
            self.assertRegex(paper["zenodo"], r"^https://zenodo\.org/records/\d+/latest$")
            if paper.get("support_bundle_sha256"):
                self.assertRegex(paper["support_bundle_sha256"], r"^[0-9a-f]{64}$")
                self.assertTrue(paper.get("support_bundle"))

    def test_paper36_citation_links_claims_and_sitemap(self):
        relative = "papers/paper-36.html"
        url = f"https://dfife.github.io/{relative}"
        papers = json.loads((ROOT / "data/papers.json").read_text())
        paper = papers[-1]
        page = (ROOT / relative).read_text()
        parser = PageParser()
        parser.feed(page)
        article = next(
            item for document in parser.json_ld for item in json.loads(document)["@graph"]
            if item["@type"] == "ScholarlyArticle"
        )
        self.assertEqual(article["url"], url)
        self.assertEqual(article["version"], "1.0")
        self.assertEqual(article["identifier"]["value"], "10.5281/zenodo.24765251")
        self.assertIn(paper["doi"], article["sameAs"])
        self.assertIn(f'content="{paper["zenodo"]}" name="citation_public_url"', page)
        self.assertIn(paper["support_bundle"], parser.links)
        self.assertIn(paper["support_bundle_asset"], parser.links)
        self.assertEqual(paper["support_bundle_sha256"], "00e7aeb85f8db5b9037e427f6062e243d644127be9d2cbba1cf50c89b0e07238")
        self.assertIn(f'paper36-v1.0.tar.gz</a> SHA-256 · {paper["support_bundle_sha256"]}', page)
        self.assertIn('SHA256SUMS.txt</a> SHA-256 · cf33508e47bd58103dc73300edcfe1ea9e8960ae4a8f85c0555a4fc2ac5109cb', page)
        self.assertIn(paper["doi"], parser.links)
        self.assertEqual(
            set(re.findall(r'id="(36\.[PTB][0-9]+[ab]?)"', page)),
            {"36.P1", "36.P1a", "36.P1b", "36.P2", "36.P3", "36.P4"}
            | {f"36.T{i}" for i in range(1, 12)}
            | {f"36.B{i}" for i in range(1, 7)},
        )
        for href in parser.links + [article["image"]]:
            target = urlsplit(urljoin(url, href))
            if target.netloc == "dfife.github.io":
                file = ROOT / (target.path.lstrip("/") or "index.html")
                self.assertTrue(file.exists(), href)
                if target.fragment:
                    self.assertIn(f'id="{target.fragment}"', file.read_text(), href)
        for sitemap in ("sitemap.xml", "sitemap-main.xml", "sitemap-papers.xml"):
            entries = ET.parse(ROOT / sitemap).findall(".//{*}loc")
            self.assertEqual([entry.text for entry in entries].count(url), 1, sitemap)

    def test_crossings_are_byte_identical(self):
        raw = (ROOT / "data/crossings.json").read_bytes()
        self.assertEqual(
            sha256_bytes(raw),
            "a73b1f3614c9b6c07e312d2103c95bbdef6be8c3e1f37a92c6bf93979a05e1f7",
        )
        self.assertEqual(len(json.loads(raw)), 70)

    def test_scorecard_and_lithium_scientific_surfaces_are_unchanged(self):
        scorecard = (ROOT / "scorecard.html").read_bytes()
        table = re.search(rb'<table[^>]*class="scorecard-table".*?</table>', scorecard, re.S)
        self.assertIsNotNone(table)
        self.assertEqual(
            sha256_bytes(table.group()),
            "6dc37137972ce1fd37929c2283bf5a5b46411f3a1f2c07c3831743894b716f58",
        )
        lithium = (ROOT / "lithium.html").read_bytes()
        science = re.search(rb'<section class="content-section compact">.*?</section>', lithium, re.S)
        self.assertIsNotNone(science)
        self.assertEqual(
            sha256_bytes(science.group()),
            "e0f65333c5a53b661e4fcc73e06f24af500c0006da6da58f319feaad01c5a061",
        )

    def test_preserved_public_tools_and_archive_labels(self):
        for relative in (
            "calculator.html",
            "calculator-theorems.html",
            "lithium.html",
            "scorecard.html",
            "io-framework.html",
            "data/aio_calculator_bundle.json",
        ):
            self.assertTrue((ROOT / relative).is_file(), relative)
        self.assertIn("Archived IO Framework Scorecard", (ROOT / "scorecard.html").read_text())
        self.assertRegex(
            (ROOT / "scorecard.html").read_text(),
            r"not the .*?Bound-or-Unbound Evidence Monitor",
        )
        self.assertIn("Preserved continuing bound-work archive", (ROOT / "io-framework.html").read_text())


class SiteContractTests(unittest.TestCase):
    def test_homepage_states_equal_branches_and_governance_boundary(self):
        page = (ROOT / "index.html").read_text()
        self.assertIn("Bound-or-Unbound Evidence Program", page)
        self.assertIn("Schwarzschild", page)
        self.assertIn("Kerr", page)
        self.assertIn("Infinite or unbounded", page)
        self.assertIn("organizes the work", page)
        self.assertIn("not a fourth model", page)
        self.assertIn("never counted as two independent votes", page)
        self.assertIn("There is no clear answer yet", page)
        self.assertIn("Two specific acoustic and supernova tests", page)
        self.assertIn("Paper 36’s closed-universe models", page)
        self.assertIn("overall ranking remains open", page)
        self.assertNotIn("PLANCK_CMB_GEOMETRY/Q423", page)
        self.assertNotIn("S0=P1_BOUND_COSMOLOGICAL_CHASSIS", page)
        self.assertLess(len(page.splitlines()), 260)

    def test_bridge_is_always_running_and_crossings_are_retained(self):
        page = (ROOT / "bridge-map.html").read_text()
        script = (ROOT / "assets/js/bridge-map.js").read_text()
        self.assertIn("Where General Relativity Meets Quantum Mechanics", page)
        self.assertIn("continuing check on every current result", page)
        self.assertIn("A local gap does not stop the whole program", page)
        self.assertGreaterEqual(page.count('class="resource-card grqm-unified-card"'), 12)
        self.assertEqual(
            page.count("Closest prior literature &amp; what is novel here:"),
            page.count('class="resource-card grqm-unified-card"'),
        )
        self.assertEqual(
            page.count("General Relativity (GR) Formula"),
            page.count('class="resource-card grqm-unified-card"'),
        )
        self.assertEqual(
            page.count("Quantum Mechanics (QM) Formula"),
            page.count('class="resource-card grqm-unified-card"'),
        )
        self.assertEqual(
            page.count("Exact Mathematical Connection (GR ↔ QM Bridge)"),
            page.count('class="resource-card grqm-unified-card"'),
        )
        self.assertIsNone(re.search(r"\bQ\d{2,4}\b", page))
        self.assertIn("grqm-unified-card", script)

    def test_ai_guidance_and_participation(self):
        for_ai = (ROOT / "for-ai.html").read_text()
        llms = (ROOT / "llms.txt").read_text()
        participate = (ROOT / "participate.html").read_text()
        for text in (for_ai, llms):
            self.assertIn("Bound-or-Unbound Evidence Program", text)
            self.assertIn("UNTESTED", text)
            self.assertIn("compatibility", text.lower())
            self.assertIn("evidential", text.lower())
            self.assertIn("December 2026 assessment", text)
            self.assertIn("PLANCK_CMB_GEOMETRY/Q423", text)
            self.assertIn("S0=P1_BOUND_COSMOLOGICAL_CHASSIS", text)
            self.assertIn("not a fourth", text.lower())
        self.assertIn("newcomer route", participate.lower())
        self.assertIn("formal expert route", participate.lower())
        self.assertIn("mailto:david@fife.cc", participate)

    def test_public_discord_placement_and_authority_boundary(self):
        invite = "https://discord.gg/TtdppFqZ99"
        safe_link = f'href="{invite}" rel="noreferrer" target="_blank"'
        home = (ROOT / "index.html").read_text()
        participate = (ROOT / "participate.html").read_text()

        self.assertIn("Discuss the evidence in public", home)
        self.assertIn(
            "Join enthusiasts and skeptics comparing the Schwarzschild, Kerr, and Infinite models. Discord is for provisional discussion; reviewed research is kept in the lab’s detailed internal records, and this website presents the current public summary.",
            home,
        )
        self.assertIn(f'<a class="button button-primary" {safe_link}>Join the public Discord</a>', home)
        self.assertLess(home.index("Discuss the evidence in public"), home.index('id="program-branches"'))

        guard = (
            "Use Discord for questions, reproductions, counterevidence, and collaboration. "
            "Discussion is provisional. It becomes a reviewed lab result only through a "
            "separate internal review; the public website then reports current findings where appropriate."
        )
        self.assertIn(guard, participate)
        discord_cta = f'<a class="button button-primary" {safe_link}>Join the public Discord</a>'
        email_cta = '<a class="button button-secondary" href="mailto:david@fife.cc?subject=Bound-or-Unbound%20Evidence%20Program">Email David</a>'
        self.assertLess(participate.index(discord_cta), participate.index(email_cta))
        summary_note = (
            '<strong>Research session summaries:</strong> We post them only on the '
            f'<a class="calc-inline-link" {safe_link}>Interior Observer Cosmology Lab Discord</a>; '
            'they are not mirrored on this website.'
        )
        self.assertIn(summary_note, participate)
        self.assertEqual(participate.count("Research session summaries:"), 1)

        html_files = sorted(ROOT.glob("*.html")) + sorted((ROOT / "papers").glob("*.html"))
        footer_link = f'<a class="footer-link" {safe_link}>Public Discord</a>'
        for path in html_files:
            page = path.read_text()
            footer = re.search(r'<footer class="footer">.*?</footer>', page, re.S)
            nav = re.search(r'<nav[^>]*class="nav-links".*?</nav>', page, re.S)
            self.assertIsNotNone(footer, path.name)
            self.assertIsNotNone(nav, path.name)
            if path.name not in {"calculator.html", "calculator-theorems.html"}:
                self.assertIn(footer_link, footer.group(), path.name)
            self.assertNotIn(invite, nav.group(), path.name)

        for relative in ("evidence-monitor.html", "ask.html"):
            page = (ROOT / relative).read_text()
            self.assertEqual(page.count(invite), 1, relative)

    def test_accessibility_navigation_and_json_ld(self):
        html_files = sorted(ROOT.glob("*.html")) + sorted((ROOT / "papers").glob("*.html"))
        self.assertEqual(len(html_files), 52)
        for path in html_files:
            parser = PageParser()
            parser.feed(path.read_text())
            self.assertTrue(parser.has_skip_link, path.name)
            self.assertTrue(parser.has_main_target, path.name)
            joined = " ".join(parser.links)
            for target in (
                "evidence-monitor.html",
                "bridge-map.html",
                "papers.html",
                "calculator.html",
                "ask.html",
                "participate.html",
            ):
                self.assertIn(target, joined, f"{path.name}: {target}")
            for block in parser.json_ld:
                json.loads(block)
        css = (ROOT / "assets/css/site.css").read_text()
        self.assertIn(".skip-link", css)
        self.assertIn(":focus-visible", css)
        self.assertIn("@media (max-width: 820px)", css)

    def test_evidence_monitor_mobile_overflow_guards(self):
        page = (ROOT / "evidence-monitor.html").read_text()
        css_path = ROOT / "assets/css/site.css"
        css = css_path.read_text()
        self.assertIn(
            '<meta content="width=device-width, initial-scale=1.0" name="viewport"/>',
            page,
        )
        css_sha256 = sha256_bytes(css_path.read_bytes())
        versioned_href = f'assets/css/site.css?v={css_sha256}'
        self.assertEqual(page.count("assets/css/site.css?v="), 1)
        self.assertIn(f'<link href="{versioned_href}" rel="stylesheet"/>', page)
        self.assertRegex(
            css,
            r"\.monitor-record\s*\{[^}]*min-width:\s*0;[^}]*max-width:\s*100%;",
        )
        self.assertRegex(
            css,
            r"\.monitor-pill\s*\{[^}]*max-width:\s*100%;[^}]*overflow-wrap:\s*anywhere;",
        )
        self.assertRegex(
            css,
            r"\.monitor-dependency-root h3,[^}]*\.monitor-dependency-root code\s*\{[^}]*overflow-wrap:\s*anywhere;[^}]*word-break:\s*break-word;",
        )
        self.assertRegex(
            css,
            r"#monitor-authorities li,[^}]*#monitor-authorities code\s*\{[^}]*overflow-wrap:\s*anywhere;[^}]*word-break:\s*break-word;",
        )
        self.assertRegex(css, r"\.monitor-table-wrap\s*\{[^}]*overflow-x:\s*auto;")

    def test_sitemaps_and_metadata_expose_new_hierarchy(self):
        for relative in ("sitemap.xml", "sitemap-pages.xml"):
            text = (ROOT / relative).read_text()
            self.assertIn("evidence-monitor.html", text)
            self.assertIn("participate.html", text)
            self.assertIn("for-ai.html", text)
            self.assertIn("glossary.html", text)
        for relative in ("index.html", "evidence-monitor.html", "participate.html"):
            text = (ROOT / relative).read_text()
            self.assertIn("Interior Observer Cosmology Lab", text)

    def test_reader_first_monitor_keeps_machine_metadata_optional(self):
        page = (ROOT / "evidence-monitor.html").read_text()
        script = (ROOT / "assets/js/evidence-monitor.js").read_text()
        self.assertIn("It starts with ordinary language", page)
        self.assertIn("Technical details", page)
        self.assertIn("reader-friendly summary of the lab’s detailed internal research records", page)
        self.assertIn("No separate public proof page is linked from this summary", script)
        self.assertIn("escapeHtml(assessment.public_summary)", script)
        self.assertNotIn(".toLowerCase())} change the relative evidence", script)
        self.assertNotIn("family family", script)
        self.assertNotIn("has no transported the", script)
        for phrase in (
            "question:",
            "finding:",
            "assumptions:",
            "unresolved:",
            "why:",
            "No winner selected",
            "Public evidence path",
        ):
            self.assertIn(phrase, script)
        for record in json.loads((ROOT / "data/evidence-monitor.json").read_text())["records"]:
            self.assertIn(record["canonical_id"], script)
        self.assertIn("Canonical record ID", script)
        self.assertIn("Current source SHA256", script)
        self.assertIn("Exact GR–QM triage", script)
        for translation in (
            "Mathematically derived under stated assumptions",
            "Useful comparison, not evidence for a particular branch",
            "Applicability to this branch remains unresolved",
            "Does not determine whether the universe is bound or unbound",
            "Active result",
            "Contextual comparison",
        ):
            self.assertIn(translation, script)

    def test_plain_language_glossary_has_required_terms(self):
        page = (ROOT / "glossary.html").read_text()
        required = (
            "Interior Observer (IO)",
            "Exterior Observer (EO)",
            "Branch",
            "Bound universe",
            "Unbounded or Infinite universe",
            "Compatibility",
            "Evidence direction or lean",
            "Selector",
            "Guard",
            "UNTESTED / not yet tested",
            "Current reviewed result",
            "Archive",
            "GR–QM check",
            "Kerr branch",
            "Schwarzschild branch",
            "Infinite branch",
            "MOTS",
            "Observer readout",
            "Context or diagnostic",
        )
        for term in required:
            self.assertIn(term, page)

    def test_public_internal_boundary_is_consistent(self):
        index = (ROOT / "index.html").read_text()
        monitor = (ROOT / "evidence-monitor.html").read_text()
        for_ai = (ROOT / "for-ai.html").read_text()
        llms = (ROOT / "llms.txt").read_text()
        self.assertIn("full working records are not directly public", index)
        self.assertIn("when a current result has no separate public proof page", monitor.lower())
        self.assertIn("This site is a projection, not the internal ledger", for_ai)
        self.assertIn("Do not tell a public reader to query the internal MCP service", llms)
        self.assertIn("does not by itself make the mathematics publicly inspectable", llms)
        for relative in ("index.html", "evidence-monitor.html", "ask.html", "participate.html"):
            self.assertNotIn("gathers auditable", (ROOT / relative).read_text().lower())

    def test_archive_pages_start_with_reader_explanations(self):
        papers = (ROOT / "papers.html").read_text()
        calculator = (ROOT / "calculator.html").read_text()
        bridge = (ROOT / "bridge-map.html").read_text()
        ask_script = (ROOT / "assets/js/ask.js").read_text()

        self.assertIn("This archive preserves all 36 Interior Observer Framework papers", papers)
        self.assertIn("Direct links to all 36 papers", papers)
        self.assertNotIn("Static crawl path", papers)
        self.assertNotIn("schema.org article metadata", papers)

        calculator_entrance = "This archived calculator lets you inspect results"
        specialist_copy = "publishing theorem-grade predictions with zero fitted parameters"
        calculator_main = calculator.index('<main class="calc-page"')
        self.assertLess(
            calculator.index(calculator_entrance, calculator_main),
            calculator.index(specialist_copy, calculator_main),
        )

        bridge_entrance = "Use this page to see where a gravity claim depends on quantum physics"
        specialist_copy = "General relativity (GR)"
        bridge_main = bridge.index('<main id="main-content">')
        self.assertLess(
            bridge.index(bridge_entrance, bridge_main),
            bridge.index(specialist_copy, bridge_main),
        )
        self.assertIn('setStatus("Ready for your question", "online")', ask_script)
        self.assertNotIn("Gateway online:", ask_script)

    def test_reader_page_internal_links_resolve(self):
        for relative in (
            "index.html",
            "evidence-monitor.html",
            "bridge-map.html",
            "glossary.html",
            "ask.html",
            "participate.html",
            "research-notes.html",
            "for-ai.html",
        ):
            parser = PageParser()
            parser.feed((ROOT / relative).read_text())
            for href in parser.links:
                if href.startswith(("https://", "http://", "mailto:")):
                    continue
                target, _, fragment = href.partition("#")
                if not target or target == "/":
                    target_path = ROOT / ("index.html" if target == "/" else relative)
                else:
                    target_path = ROOT / target
                self.assertTrue(target_path.exists(), f"{relative}: broken {href}")
                if fragment and target_path.suffix == ".html":
                    self.assertIn(f'id="{fragment}"', target_path.read_text(), f"{relative}: missing {href}")


if __name__ == "__main__":
    unittest.main()
