import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'chengyeoa-develop-skill'

def load(name):
    spec = importlib.util.spec_from_file_location(name, SKILL / 'scripts' / (name + '.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

repo = load('repo_snapshot')
fixtures = load('check_fixture_manifest')

class SnapshotTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name)
        self.git('init', '-q')
        self.git('config', 'user.name', 'Skill Fixture')
        self.git('config', 'user.email', 'fixture@example.invalid')
        (self.path/'one.txt').write_text('one')
        self.git('add', 'one.txt')
        self.git('commit', '-qm', 'initial')
    def tearDown(self): self.tmp.cleanup()
    def git(self, *args):
        return subprocess.check_output(['git','-C',str(self.path),*args],stderr=subprocess.DEVNULL,text=True).strip()
    def test_clean_and_same_commit(self):
        value=repo.snapshot(self.path,['HEAD'])
        self.assertTrue(value['clean'])
        self.assertEqual(value['comparisons'][0]['relation'],'same_commit')
    def test_different_history_same_tree(self):
        initial=self.git('rev-parse','HEAD')
        self.git('commit','--allow-empty','-qm','different history')
        value=repo.snapshot(self.path,[initial])
        self.assertEqual(value['comparisons'][0]['relation'],'same_tree_different_history')
    def test_content_change(self):
        initial=self.git('rev-parse','HEAD')
        (self.path/'one.txt').write_text('two')
        self.git('commit','-am','changed','-q')
        self.assertEqual(repo.snapshot(self.path,[initial])['comparisons'][0]['relation'],'different_tree')
    def test_dirty_and_untracked_are_reported_without_mutation(self):
        (self.path/'one.txt').write_text('dirty')
        (self.path/'two.txt').write_text('untracked')
        before=self.git('status','--porcelain')
        value=repo.snapshot(self.path)
        self.assertFalse(value['clean'])
        self.assertEqual((value['tracked_changes'],value['untracked_files']),(1,1))
        self.assertEqual(before,self.git('status','--porcelain'))
    def test_rename_count(self):
        self.git('mv','one.txt','a new name.txt')
        self.assertEqual(repo.snapshot(self.path)['tracked_changes'],1)
    def test_missing_remote_ref_is_not_claimed_verified(self):
        self.assertEqual(repo.snapshot(self.path,['origin/main'])['comparisons'],[{'ref':'origin/main','exists_locally':False}])
    def test_detached_head(self):
        self.git('checkout','--detach','-q')
        self.assertIsNone(repo.snapshot(self.path)['branch'])
    def test_invalid_repo(self):
        with tempfile.TemporaryDirectory() as other:
            with self.assertRaises(ValueError): repo.snapshot(other)
    def test_ignored_files_limit(self):
        (self.path/'.gitignore').write_text('private.env\n')
        self.git('add','.gitignore');self.git('commit','-qm','ignore')
        (self.path/'private.env').write_text('synthetic-only')
        result=repo.snapshot(self.path)
        self.assertTrue(result['clean']);self.assertIn('ignored files',result['limits'])

class ManifestTest(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((SKILL/'assets/fixture-manifest.example.json').read_text())
    def test_child_before_parent(self):
        plan=fixtures.validate(self.data)
        self.assertEqual([r['object'] for r in plan['cleanup_order']],['case:sample-case-created','customer:sample-customer-created'])
        self.assertIn('No action executed',plan['notice'])
    def test_protected_intersection(self):
        self.data['protected'].append({'kind':'case','id':'sample-case-created'})
        with self.assertRaisesRegex(ValueError,'protected'):fixtures.validate(self.data)
    def test_wrong_run(self):
        self.data['objects'][0]['run_id']='another-run'
        with self.assertRaisesRegex(ValueError,'provenance'):fixtures.validate(self.data)
    def test_wrong_environment(self):
        self.data['objects'][0]['environment']='production'
        with self.assertRaisesRegex(ValueError,'provenance'):fixtures.validate(self.data)
    def test_not_created_by_run(self):
        self.data['objects'][0]['created_by_run']=False
        with self.assertRaisesRegex(ValueError,'provenance'):fixtures.validate(self.data)
    def test_wildcard(self):
        self.data['objects'][0]['id']='test-*'
        with self.assertRaisesRegex(ValueError,'Exact'):fixtures.validate(self.data)
    def test_duplicate(self):
        self.data['objects'].append(copy.deepcopy(self.data['objects'][0]))
        with self.assertRaisesRegex(ValueError,'Duplicate'):fixtures.validate(self.data)
    def test_cycle(self):
        self.data['objects'][0]['depends_on']=['case:sample-case-created']
        with self.assertRaisesRegex(ValueError,'cycle'):fixtures.validate(self.data)
    def test_unlisted_dependency(self):
        self.data['objects'][0]['depends_on']=['customer:unlisted']
        with self.assertRaisesRegex(ValueError,'Dependency'):fixtures.validate(self.data)
    def test_protected_dependency_not_deleted(self):
        self.data['objects'][0]['depends_on']=['case:existing-case-protected']
        self.assertEqual(len(fixtures.validate(self.data)['cleanup_order']),2)
    def test_version_required(self):
        del self.data['objects'][0]['expected_version']
        with self.assertRaisesRegex(ValueError,'version'):fixtures.validate(self.data)
    def test_boolean_not_version(self):
        self.data['objects'][0]['expected_version']=True
        with self.assertRaisesRegex(ValueError,'version'):fixtures.validate(self.data)
    def test_creation_evidence_required(self):
        self.data['objects'][0]['evidence']=''
        with self.assertRaisesRegex(ValueError,'evidence'):fixtures.validate(self.data)
    def test_authorization_reference_required(self):
        self.data['authorization_reference']=''
        with self.assertRaisesRegex(ValueError,'authorization'):fixtures.validate(self.data)
    def test_cli_does_not_modify_plan(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'plan.json';path.write_text(json.dumps(self.data))
            before=path.read_bytes()
            result=subprocess.run(['python3',str(SKILL/'scripts/check_fixture_manifest.py'),str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,0);self.assertEqual(path.read_bytes(),before)
    def test_invalid_json_cli(self):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'bad.json';path.write_text('{')
            result=subprocess.run(['python3',str(SKILL/'scripts/check_fixture_manifest.py'),str(path)],capture_output=True,text=True)
            self.assertEqual(result.returncode,1);self.assertFalse(json.loads(result.stdout)['valid_structure'])

if __name__=='__main__':unittest.main()
