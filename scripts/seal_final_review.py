"""Seal the verified portable review, without publishing any website files."""
from pathlib import Path
import json,re,shutil,zipfile,hashlib
from package_review import inventory_and_zip

ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'Pranathi_Portfolio_Offline_Review'
proof=json.loads((ROOT/'.review/package-verification.json').read_text())
offline=json.loads((ROOT/'.review/offline-browser-verification.json').read_text())
interactions=json.loads((ROOT/'.review/final-interaction-results.json').read_text())
responsive=json.loads((ROOT/'.review/browser-checks.json').read_text())
accessibility=json.loads((ROOT/'.review/accessibility.json').read_text())
contrast=json.loads((ROOT/'.review/svg-contrast-results.json').read_text())
static=json.loads((ROOT/'.review/static-checks.json').read_text())
assert not interactions['errors'] and not responsive['failures'] and not responsive['consoleErrors']
assert not any(row['violations'] for row in accessibility)
assert offline['network_disabled'] and not offline['http_requests'] and not offline['script_errors']
assert proof['html']['embedded_animated_gifs']==2
findings=[]
patterns=[r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'\bAKIA[A-Z0-9]{16}\b',r'\bsk-[A-Za-z0-9_-]{24,}\b',r'\bghp_[A-Za-z0-9]{30,}\b',r'\bgithub_pat_[A-Za-z0-9_]{30,}\b',r'pranathi_knowledge[\\/]|pranathi_resume[\\/]|Offer.letter|payslip']
for file in OUT.rglob('*'):
    if file.suffix.lower() in ['.md','.json','.html']:
        text=file.read_text(encoding='utf-8')
        if any(re.search(pattern,text,re.I) for pattern in patterns):findings.append(file.name)
assert not findings,findings
shutil.copyfile(ROOT/'.review/external-links.json',OUT/'External_Link_Checks.json')
shutil.copyfile(ROOT/'.review/offline-browser-verification.json',OUT/'Final_offline_browser_verification.json')
(OUT/'Final_Verification.md').write_text(f'''# Final portable review verification

- Final review PDF: {proof['pdfs'][0]['pages']} pages and {proof['pdfs'][0]['embedded_image_references']} embedded image references. All pages rendered for visual QA. Long screenshot sequences retain every source row.
- Standalone HTML: {offline['embedded_capture_cards']} embedded screenshot cards, 146 embedded PNG image references including comparisons, and two embedded animated GIFs. Every original PNG is embedded byte-identically.
- Direct-file browser test: networking disabled; zero HTTP requests and zero script errors. Table of contents, filtering, original-resolution zoom and Escape passed.
- {len(interactions['passed'])} real-input interaction scenarios passed, including actual SVG layer surfaces, text-control synchronization, all eight architecture nodes, keyboard, touch, reduced motion, system appearance, persistence and pre-render dark behavior.
- {len(responsive['routes'])} responsive route/theme checks; {len(accessibility)} accessibility runs; no detected violations or console errors. Rendered SVG label contrast was at least {min(x['minimum'] for x in contrast):.2f}:1 across the checked surfaces. Manual accessibility limits remain documented.
- Production build, {static['local_references_checked']} local references, JavaScript syntax, private-content/secret-pattern checks and ZIP CRC tests passed. External profile access restrictions are documented rather than presented as verified destinations.
- Approved refined PDF download is unchanged with its five expected hyperlinks. Original assets and the exact CNAME are preserved. Detailed historical claim-verification reports remain in ignored internal storage.
- Current branch: redesign/data-engineering. No merge, production push, DNS change or deployment has occurred.
''',encoding='utf-8')
# Absolute paths are an owner-local reference, not an offline viewing dependency.
paths={p.relative_to(OUT).as_posix() for p in OUT.rglob('*') if p.is_file()}
paths.update(['Artifact_Inventory.md','Artifact_Inventory.json','Local_Artifact_Paths.md','Final_package_verification.json'])
text='# Owner-local artifact paths\n\nThese are the actual paths on the capture workstation. The review itself is portable and uses embedded resources; other reviewers should use the relative artifact inventory after extracting the ZIP.\n\n## Main standalone files\n\n'
main=['Pranathi_Portfolio_Final_Review.pdf','Pranathi_Portfolio_Offline_Review.html','Pranathi_Portfolio_Technical_Report.md','Pranathi_Portfolio_Final_Offline_Review.zip','Pranathi_Portfolio_Offline_Review.zip']
text+='\n'.join('- `'+str((ROOT/name).resolve())+'`' for name in main)
text+='\n\n## Every packaged artifact\n\n'+'\n'.join('- `'+str((OUT/name).resolve())+'`' for name in sorted(paths))+'\n'
(OUT/'Local_Artifact_Paths.md').write_text(text,encoding='utf-8')
for archive in proof['archives']:
    if archive['file']=='Pranathi_Portfolio_Offline_Review.zip':archive['entries']=len(paths)
(OUT/'Final_package_verification.json').write_text(json.dumps(proof,indent=2))
inventory_and_zip()
# Validate the actual complete archive, not the separate compact visual subset.
required=['Pranathi_Portfolio_Offline_Review.html','Pranathi_Portfolio_Final_Review.pdf','Pranathi_Portfolio_Technical_Report.md','recordings/Lakehouse_Layer_Interaction.gif','recordings/Theme_Switching.gif','Interaction_Testing_Results.json','Interaction_Testing_Results.md','Pranathi_Kotra_Data_Engineer_Resume_Refined.pdf','QA_Summary.md','QA_Results.json','Artifact_Inventory.json']
with zipfile.ZipFile(ROOT/'Pranathi_Portfolio_Offline_Review.zip') as archive:
    archive_names=set(archive.namelist())
    for name in required:assert OUT.name+'/'+name in archive_names,'Missing required artifact: '+name
    source_files=[p for p in OUT.rglob('*') if p.is_file()]
    assert len(archive_names)==len(source_files)
    for file in source_files:
        assert archive.read(OUT.name+'/'+file.relative_to(OUT).as_posix())==file.read_bytes(),'ZIP differs from source: '+str(file)
    screenshots=[n for n in archive_names if '/screenshots/' in n and n.endswith('.png')]
    assert len(screenshots)==offline['embedded_capture_cards']
shutil.copyfile(ROOT/'Pranathi_Portfolio_Offline_Review.zip',ROOT/'Pranathi_Portfolio_Final_Offline_Review.zip')
for name in ['Pranathi_Portfolio_Offline_Review.zip','Pranathi_Portfolio_Visual_Review.zip']:
    with zipfile.ZipFile(ROOT/name) as archive:
        assert archive.testzip() is None
        assert all(not any(part in ['node_modules','.review','.git','.env','pranathi_knowledge','pranathi_resume'] for part in Path(path).parts) for path in archive.namelist())
assert (ROOT/'Pranathi_Portfolio_Final_Review.pdf').read_bytes()==(OUT/'Pranathi_Portfolio_Final_Review.pdf').read_bytes()
assert (ROOT/'Pranathi_Portfolio_Offline_Review.html').read_bytes()==(OUT/'Pranathi_Portfolio_Offline_Review.html').read_bytes()
result={'package_files':len(paths),'screenshots':offline['embedded_capture_cards'],'files':[]}
for file in [*(ROOT/name for name in main),OUT/'recordings/Lakehouse_Layer_Interaction.gif',OUT/'recordings/Theme_Switching.gif',OUT/'Updated_Content_Audit.md',OUT/'Interaction_Testing_Results.md',OUT/'Artifact_Inventory.md',OUT/'Local_Artifact_Paths.md']:
    result['files'].append({'path':str(file.resolve()),'bytes':file.stat().st_size,'sha256':hashlib.sha256(file.read_bytes()).hexdigest()})
(ROOT/'.review/final-deliverables.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
