"""Current, private review records for the human-copy and SVG interaction pass."""
from pathlib import Path
import json,shutil,re

def update_final_documents(root,out,data):
    interaction=json.loads((root/'.review/final-interaction-results.json').read_text())
    contrast=json.loads((root/'.review/svg-contrast-results.json').read_text())
    count=len(json.loads((out/'screenshot-manifest.json').read_text()))
    minimum=min(x['minimum'] for x in contrast)
    audit='''# Public content audit - final refinement

## Scope

All nine generated public pages, metadata, SVG text, accessibility labels, figure captions, project cards, skills, credentials, the web resume and footer were reviewed. The approved ivory/plum/lavender design, Manrope typography, portrait treatment, grid, spacing system and project structure remain the foundation. This was a content and interaction pass, not another redesign.

## Before and after

| Earlier public wording | Final treatment |
|---|---|
| Source-code-backed architecture | Pipeline architecture |
| Not a single verified production flow | Three approaches to processing incident data |
| Deployed run unverified | Declarative pipeline design, with execution work in Next steps |
| What the source establishes | Technical walkthrough |
| Implementation status | Project overview |
| Candidate/evidence/verification language | Removed from public pages; detailed records kept privately |
| Repeated learning-project caveats | Natural project descriptions, with technical training identified where relevant |
| Credential verification pending | No placeholder personal-verification link; the actual issuer overview remains clearly labelled |
| Source available | Explore the repository / project walkthrough |

## Voice and accuracy

The hero and About use first person, with current Accenture employment, Qualcomm reporting experience and the full DP-750 title intact. The chronology and approved numerical claims are unchanged. The Fire Incident page explains ingestion, schemas, transformations, Delta storage and SQL queries directly. Missing header validation, reproducibility, recovery/duplicate tests, automated quality rules, configured DLT execution and measured performance remain together under Next steps.

RetailIQ remains planned and TransitPulse remains a concept; neither is presented as completed implementation. Academic projects remain an archive without invented model scores or security guarantees. No production delivery, ownership, successful DLT execution or benchmark was added by this wording change. The approved downloadable PDF is unchanged; its conservative wording remains the approved document rather than being silently rewritten.

## Privacy

Detailed historical claim-verification reports were copied to ignored internal review storage and removed from the public repository tree. Existing private knowledge sources were not overwritten. No private career-planning material, salary targets, internal staffing information, employer documents or confidential client data appear on the public site. The portable package is a private review artifact and is excluded from the deployment build.

## Publication-approval refinements

The lakehouse example is labelled “Sample data” and sits separately from the Fire Incident case study's genuine saved notebook output. “Select a layer to explore.” appears immediately beneath the illustration. Supporting technology labels, experience descriptions and diagram captions are slightly larger within the existing Manrope hierarchy. Every interactive SVG control has hover, focus, pressed and selected styling using the same theme tokens.

The work index reuses the existing architecture as a restrained Fire Incident thumbnail. Duplicate planned-project descriptions were removed, and RetailIQ's repository link now accurately describes its outline rather than claiming SQL or notebook exports. RetailIQ remains planned; TransitPulse remains a concept. The approved resume, chronology, professional links and credential titles are preserved. The official Microsoft overview and public GitHub destinations responded successfully; LinkedIn and LeetCode limit automated requests. Personal credential URLs remain unavailable and have not been invented.

The enhanced mobile navigation state is established in the synchronous bootstrap before styles render. This prevents a first-paint jump from an expanded static menu to the collapsed interactive menu while retaining the readable no-JavaScript fallback.

The complete archive is named Pranathi_Portfolio_Final_Offline_Review.zip. It contains the standalone HTML, full PDF, Markdown report, original screenshots, both GIFs, actual JSON browser results, approved resume and QA summary. The compact Visual Review ZIP is a separate legacy subset and should not be used as the complete handoff.
'''
    (out/'Updated_Content_Audit.md').write_text(audit,encoding='utf-8')
    interaction_text='# Interaction testing results\n\nReal browser input was used, rather than synthetic dispatch or forced clicks.\n\n'+''.join('- '+x+'.\n' for x in interaction['passed'])+f'\nJavaScript errors: {len(interaction["errors"])}.\n\n'
    interaction_text+='## Contrast and manual SVG checks\n\nRendered SVG foreground colors were checked against their plate, canvas and selected-node surfaces. The lowest checked label contrast was '+f'{minimum:.2f}:1'+'. The checks cover lakehouse, Fire Incident and retail illustrations in light and dark appearance. Automated accessibility tools leave some SVG checks incomplete, so these calculations supplement, rather than replace, full assistive-technology review.\n'
    (out/'Interaction_Testing_Results.md').write_text(interaction_text,encoding='utf-8')
    shutil.copyfile(root/'.review/final-interaction-results.json',out/'Interaction_Testing_Results.json')
    shutil.copyfile(root/'.review/svg-contrast-results.json',out/'SVG_Contrast_Results.json')
    theme='''# Light and dark appearance

The navigation now has an always-discoverable Sun/Moon control on desktop and mobile. System appearance is used on first visit. A manual choice persists across page navigation and future visits; later system changes are followed only while no manual preference exists. A small synchronous bootstrap applies the appearance before stylesheet rendering and before the deferred interaction script. The pre-render test deliberately blocks the deferred script and still observes the saved dark background.

| Token | Light | Dark |
|---|---|---|
| Canvas | #F8F7F4 | #211D2D |
| Secondary | #F0EDF4 | #292335 |
| Elevated | #FCFBF9 | #30283F |
| Text | #211D35 | #F3EDF8 |
| Secondary text | #625C70 | #C5BCD0 |
| Accent | #6F559F | #BBA3E1 |
| Border | #DCD8E0 | #4C405D |

The lakehouse, Fire Incident and retail SVGs inherit shared CSS variables. Project previews, diagrams, navigation, inputs, tabs, code, tables and cards share those tokens. Authentic screenshots, portrait imagery and issuer badge artwork retain their original colors. Layout and interactions are identical in both appearances. Reduced-motion preferences remove layer elevation and transitions. With JavaScript disabled, the static content remains readable and system dark appearance still works through CSS.

The GIFs are sampled browser captures of working controls, not benchmark recordings. They are included as optional visual review evidence; the live site does not load them.
'''
    (out/'Light_Dark_Theme_Comparison.md').write_text(theme,encoding='utf-8')
    design=(out/'Design_System.md').read_text(encoding='utf-8')
    design+='\n\n## Final interaction pass\n\n'+theme.split('\n\n',1)[1]+'\nActual SVG layers are individually keyboard/touch/pointer accessible and share state with the existing text controls. The detail panel, technology labels, illustrative sample table and pagination update together. The Fire Incident nodes select a technical explanation and the matching implementation tab; tabs also select the diagram. Only the examples are illustrative. They are never presented as project output.\n'
    (out/'Design_System.md').write_text(design,encoding='utf-8')
    report=(out/'Pranathi_Portfolio_Technical_Report.md').read_text(encoding='utf-8')
    report=report.replace('Review date: 10 December 2026.','Review date: 10 December 2026. Final human-content and interaction pass.')
    report=report.replace('a source-backed Databricks learning project','a Databricks project walkthrough')
    report+='\n\n---\n\n'+audit+'\n\n'+interaction_text+'\n\n'+theme
    report+=f'\n\n## Final portable artifacts\n\nThe final review PDF embeds the major page screenshots, all three selected lakehouse stages and key architecture-node states. The standalone HTML embeds all {count} original-resolution PNGs and both browser-captured GIFs, together with the technical findings. The screenshot manifest and artifact inventory list the files independently. No essential evidence needs a running server.\n'
    (out/'Pranathi_Portfolio_Technical_Report.md').write_text(report,encoding='utf-8');shutil.copyfile(out/'Pranathi_Portfolio_Technical_Report.md',root/'Pranathi_Portfolio_Technical_Report.md')
    (out/'QA_Summary.md').write_text((out/'QA_Summary.md').read_text(encoding='utf-8')+'\n\n'+interaction_text,encoding='utf-8')
    inventory=(out/'Image_Asset_Inventory.md').read_text(encoding='utf-8')+'\n\n## Inline SVG refinement\n\nThe original isometric geometry remains. Inline SVG enables independently selectable layers, paths and output controls. New illustration values use the shared theme palette; the Fire Incident and retail diagrams are also inline and theme-aware. There is no image inversion. All illustrative data is explicitly labelled. No new dashboards or execution results were generated.\n'
    (out/'Image_Asset_Inventory.md').write_text(inventory,encoding='utf-8')
    # Stale verification files from an earlier package are not evidence for this pass.
    for name in ['Final_Verification.md','Final_package_verification.json','Final_offline_browser_verification.json']:
        file=out/name
        if file.exists():file.unlink()
    data['report']=report
    return data
