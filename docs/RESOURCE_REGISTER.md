# Resource Register

**Verification date:** 2026-11-28. “Verified” means the official source was checked on that date; continuously updated pages may change afterward. Use versioned citations in lessons. No external source is a runtime dependency.

## Pinned required baselines

| Resource | Version/status on 2026-11-28 | Official source | Use |
|---|---|---|---|
| MITRE ATT&CK | v20.1 current; content release dated 2026-10-13; minor update recorded 2026-11-05 | [Version history](https://attack.mitre.org/resources/versions/), [updates](https://attack.mitre.org/resources/updates/) | M7, M8, M10, M11. Pin mapping release and record object ID/version; mapping is descriptive. |
| OWASP Top 10 | 2025 official release | [Official Top 10:2025](https://top10.owasp.org/2025/) | M5 awareness taxonomy; not a testing methodology or completeness claim. |
| OWASP ASVS | 5.0.0 stable, published 2025-05-30 | [ASVS overview](https://asvs.owasp.org/), [downloads](https://asvs.owasp.org/downloads/) | M5 verification requirement selection and traceability. |
| OWASP WSTG | 4.2 stable; 5.0 development | [Project status](https://owasp.org/projects/web-security-testing-guide), [v4.2](https://wstg.owasp.org/v4.2/), [official repository](https://github.com/OWASP/wstg) | M5 test planning. Cite versioned v4.2 IDs; label 5.0 content development-only. |
| Microsoft Sysmon | v15.22, published 2026-09-10 | [Microsoft Sysinternals Sysmon](https://learn.microsoft.com/sysinternals/downloads/sysmon) | M3, M8 and synthetic telemetry packets. Installation is not required; records model event fields only. |

## Other resources

| Resource | Official URL | Version/revision | Verification | Status | Modules |
|---|---|---|---|---|---|
| MITRE ATT&CK Emulation Plans | https://attack.mitre.org/resources/adversary-emulation-plans/ | Release-specific plan; pin separately | URL checked 2026-11-28; plan revision not yet pinned | Maintained content | M7, M11; tabletop only |
| OWASP API Security Top 10 | https://owasp.org/www-project-api-security/ | Edition must be selected per lesson; not verified to a dated edition here | URL checked 2026-11-28; edition pending lesson selection | Project page, changing | M5 |
| OWASP WebGoat | https://owasp.org/www-project-webgoat/ | Learner-installed version unknown | URL checked 2026-11-28; installation/version not verified | Maintained project | M5 optional manual local lab |
| Microsoft Windows security | https://learn.microsoft.com/windows/security/ | OS page/release-specific; cite exact page at lesson authoring | URL checked 2026-11-28; page revision not pinned | Continuously updated | M3, M4, M8 |
| Microsoft Active Directory | https://learn.microsoft.com/windows-server/identity/ | Server release-specific; no single version asserted | URL checked 2026-11-28; exact article pending | Continuously updated | M4 |
| PowerShell documentation | https://learn.microsoft.com/powershell/ | Edition/version must be named per reference | URL checked 2026-11-28; exact page pending | Continuously updated | M3 optional reading; no platform command execution |
| Linux man-pages | https://man7.org/linux/man-pages/ | Page and release not pinned | URL checked 2026-11-28; revision pending | Continuously maintained | M2 |
| Python docs | https://docs.python.org/3/ | Project currently declares Python ≥3.11; select matching archived docs at implementation | URL checked 2026-11-28; versioned docs not yet selected | Versioned releases plus current docs | M6 |
| IETF RFC Editor | https://www.rfc-editor.org/ | Cite individual RFC number/status per lesson; none implied | Portal checked 2026-11-28; individual RFCs pending | Standards archive | M1 |
| Microsoft Entra | https://learn.microsoft.com/entra/ | Exact article/service version not pinned | URL checked 2026-11-28; lesson relevance pending | Continuously updated | M9 optional |
| AWS Security | https://docs.aws.amazon.com/security/ | Exact service documentation version/page pending | URL checked 2026-11-28; lesson branch pending | Continuously updated | M9 optional |
| Docker docs | https://docs.docker.com/ | Version depends on optional local install; no install required | URL checked 2026-11-28; page revision pending | Continuously updated | Optional isolation background only |
| PortSwigger Academy and Burp docs | https://portswigger.net/web-security ; https://portswigger.net/burp/documentation | Academy rolling content; learner Burp edition/build unknown | URLs checked 2026-11-28; exact build pending | Continuously updated | M5 optional; saved transcripts are default |
| Sigma specification | https://github.com/SigmaHQ/sigma | Pin commit/tag when bundling example rules; none bundled yet | URL checked 2026-11-28; revision pending | Active repository | M8 synthetic detection reading |
| ATT&CK STIX data | https://github.com/mitre-attack/attack-stix-data | Select v20.1 release/commit only if packaged | URL checked 2026-11-28; bundle not selected | Active repository | M7 optional offline mapping data |

“URL checked” does not mean a release was selected or lesson content verified. Do not display a specific version unless the course author records its official source and date. Stable concepts can be used with dated citations; development content must be visibly marked and excluded from scored required outcomes.

## Local packet and licensing policy

Use authored synthetic JSON/CSV, saved HTTP exchanges, sanitized event records, synthetic identity graphs, engagement briefs, and pre-recorded text output. Record provenance, schema, license, generation date, expected answers, and checksum in a packet manifest. Avoid bundling third-party logs/PCAPs unless license and sanitization are documented. Target core course bundle ≤25 MiB and default lab packet bundle ≤10 MiB total. No VM images, automatic downloads, live TAXII, lab control, command execution, or network access.
