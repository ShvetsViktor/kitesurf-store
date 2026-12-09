# KiteSurf Store — Testing Documentation

**Status:** Development testing consolidated; final production QA and validation pending.  
**Last updated:** 9 December 2026  
**Project:** Code Institute — Unit 4 Full Stack Frameworks with Django  
**Live website:** https://kitesurf-store-0b61f643c595.herokuapp.com/  
**Project documentation:** [README.md](README.md)  
**Final refinement:** FINAL02 (remaining submission work); FINAL01 #52 (closed, historical evidence).

## Contents

- [Testing strategy](#testing-strategy)
- [Automated testing](#automated-testing)
- [Manual functional testing](#manual-functional-testing)
- [Payment and security testing](#payment-and-security-testing)
- [Code validation](#code-validation)
- [Responsive design and accessibility](#responsive-design-and-accessibility)
- [Performance testing](#performance-testing)
- [Deployment and storage verification](#deployment-and-storage-verification)
- [Defects and regression testing](#defects-and-regression-testing)
- [Known limitations](#known-limitations)
- [Outstanding final verification](#outstanding-final-verification)
- [Testing Summary](#testing-summary)

## Testing strategy

The project uses test-driven development (TDD) where practical, combining automated tests, targeted manual browser checks, static analysis, integration verification and deployment checks. Tests focus on application behaviour, business rules, validation, ownership and payment processing rather than duplicating framework internals.

This document consolidates recorded development evidence from README.md, FINAL01 #52 and the final code-quality review. Historical PASS results apply to the implementation tested at that time; they are not evidence that every subsequent production change has been verified. No numerical code-coverage percentage or exhaustive security/accessibility certification is claimed.

## Automated testing

### Environment and execution

Python tests use Django's testing framework, pytest and pytest-django. SQLite in-memory is the default test database for both Django's runner and pytest. Normal development uses Neon PostgreSQL. Tests use the in-memory email backend. JavaScript tests use Jest and jsdom with mocked browser/network interactions where appropriate.

Standard test execution from the configured project environment:

```bash
pytest -q
npm test
python manage.py check
```

PostgreSQL-specific verification uses an isolated test database.

### Latest consolidated regression — 4 December 2026

Branch: `feature/final-code-quality`.

| Check | Result |
| --- | --- |
| Python | PASS — 258 tests, 24 subtests |
| Python duration | 9.77 seconds |
| Jest | PASS — 10 tests, 3 suites |
| Jest duration | 0.474 seconds |
| Django system check | PASS — 0 issues |
| Migration consistency | PASS — no changes detected |
| Pycodestyle | PASS — no violations |
| Pyflakes | PASS — no findings |
| JSHint | PASS — no findings |
| Git whitespace check | PASS |
| Working tree at test time | Clean |

Dependency consistency was also checked successfully; no broken requirements were reported.

### Test modules and scope

| Application / module | Recorded coverage |
| --- | --- |
| `products/tests.py` | Catalogue models, price and image constraints, admin image handling, active/inactive visibility, search, filtering, stock labels, empty results, product details, HTTP 404, image fallback |
| `bag/tests.py` | Session persistence, add/update/remove, availability, quantity validation, totals, JSON responses, HTTP methods and rendering |
| `accounts/tests.py` | Customer profiles, saved address management, validation, authentication, ownership and account deletion behaviour |
| `accounts/test_orders.py` | 12 tests covering authentication, ownership, chronological ordering, empty history, navigation, historical product information, guest privacy and missing orders |
| `checkout/tests.py`, `checkout/test_forms.py`, `checkout/test_views.py`, `checkout/test_session_reuse.py`, `checkout/test_webhooks.py` | Order models, delivery validation, guest/registered checkout, saved addresses, server-side totals, Stripe Session creation/errors/reuse/expiration, webhook validation, stock deduction, duplicate processing, payment feedback, bag clearing and email generation |
| `config/tests.py` | Project-level test module; included in full-suite execution |
| `tests/js/bag.test.js` | Four tests: header count, subtotal/total updates, removal and empty-bag state |
| `tests/js/checkout.test.js` | Saved address interaction and duplicate submission prevention |
| `tests/js/checkout-success.test.js` | Three tests: refresh scheduling, five-attempt limit and independent session counters |

The refresh tests verify timer scheduling and counters, not actual browser navigation. The Django tests verify that pending payment pages load the external script and paid pages do not.

### Historical automated results

| Date / stage | Python tests | Subtests | JavaScript |
| --- | ---: | ---: | --- |
| 10 Nov — PLAN05 | 28 | Not recorded | Not recorded |
| 12 Nov — PLAN07 | 63 | Not recorded | Not recorded |
| 17 Nov — PLAN08 | 81 | 2 | Not recorded |
| 23 Nov — FEAT01 | 129 | 6 | 4 tests |
| 25 Nov — FEAT02 | 174 | 6 | Not recorded |
| 1 Dec — FEAT03 | 246 | 24 | 7 tests / 2 suites |
| 2 Dec — FEAT04 | 258 | 24 | 7 tests / 2 suites |
| 3 Dec — asset/cache refinement | 258 | 24 | Not recorded for this run |
| 4 Dec — final code quality | 258 | 24 | 10 tests / 3 suites |

PLAN05 comprised 4 Category, 8 Product, 4 ProductImage and 12 admin tests (1.165 seconds). PLAN08 completed in approximately 1.4 seconds. FEAT04 final main regression took 9.94 seconds for Python and 0.454 seconds for Jest. PR #59 pre-merge regression took 9.70 seconds for Python and 0.505 seconds for Jest, with 258 tests, 24 subtests and 7 JavaScript tests passing. Targeted code-quality checks included 57 account tests passing and 55 checkout tests with 15 subtests passing. Following toast integration, 7 Jest tests passed in 0.403 seconds.

### PostgreSQL concurrency verification — 1 December 2026

A temporary targeted test on isolated PostgreSQL 16 simulated two successful-payment webhook requests competing for the last unit of stock.

| Scenario | Result |
| --- | --- |
| Concurrent requests processed | PASS |
| One order marked PAID | PASS |
| Other order marked STOCK_ISSUE | PASS |
| Final stock zero | PASS |
| Confirmation email triggered only for completed order | PASS |

One test passed in 0.45 seconds. Stripe event construction and email delivery were mocked. The temporary test was removed after verification and is not included in the permanent suite. This is evidence of the tested row-locking scenario, not comprehensive concurrency or load testing.

## Manual functional testing

### Product catalogue — 12 November 2026

| Scenario | Local | Heroku |
| --- | --- | --- |
| Product names and prices | PASS | PASS |
| In-stock/out-of-stock labels | PASS | PASS |
| Inactive products excluded | PASS | PASS |
| Product images and fallback | PASS | PASS |
| Full name search | PASS | PASS |
| Partial and case-insensitive search | PASS | PASS |
| Category filtering | PASS | PASS |
| Combined search and filtering | PASS | PASS |
| Empty results | PASS | PASS |
| Reset search and filters | PASS | Not separately recorded |
| Search whitespace handling | PASS | Not separately recorded |
| Search and category persistence | PASS | PASS |

### Product detail — 17 November 2026

All ten planned local scenarios were reported as passed. Heroku release v21 (`bbfe6957`) was verified for catalogue navigation, product detail routes, product information, availability, main image, thumbnails, fallback, S3 delivery and expected HTTP 404 for inactive/nonexistent products. No HTTP 500 responses were observed in the reviewed logs.

### Shopping bag — 23 November 2026

FEAT01 / #44 was manually verified locally and on Heroku following PR #45 (`9a371cc`). Recorded scope includes session-based bag operations, header integration and responsive presentation. Detailed individual validation scenarios are supported by the automated suite; separate manual results for every invalid input are not available in the consolidated record.

### Customer accounts — 25 November to 3 December 2026

FEAT02 was deployed and manually verified on Heroku on 25 November (`2360797`). The following behaviours were confirmed through existing implementation, testing and acceptance-criteria review in FINAL01 Phase 2; this table does not imply a separate manual test run for each row.

| Behaviour | Recorded result |
| --- | --- |
| Registration, login and logout | Confirmed |
| Profile viewing and editing | Confirmed |
| Saved delivery address create/read/update/delete | Confirmed |
| UK postcode validation and address ownership | Confirmed |
| Default address handling | Confirmed |
| Account deletion with password confirmation | Confirmed |
| Associated profile/address deletion and retained historical orders | Confirmed |
| Anonymous-only authentication pages | Confirmed |
| Mandatory email verification | Confirmed |
| Password recovery | Confirmed |
| Customer data ownership restrictions | Confirmed |

Actual Gmail SMTP verification and password reset email delivery, including password recovery, passed locally and on Heroku on 1 December.

### Checkout — 1 December 2026

| Local manual scenario | Result |
| --- | --- |
| Guest and registered checkout | PASS |
| Default and alternative saved address selection | PASS |
| Immediate delivery field updates | PASS |
| Stripe Test Mode payment and verified webhook | PASS |
| Successful order status update and stock deduction | PASS |
| Insufficient stock after payment | PASS |
| Checkout cancellation and retained bag | PASS |
| Declined card payment | PASS |
| Stock unchanged and bag retained after decline | PASS |
| No confirmation email after decline | PASS |
| Repeated unchanged checkout reuses order | PASS |
| Changed delivery details create replacement checkout | PASS |
| Changed quantities create replacement checkout | PASS |
| Bag cleared after confirmed payment | PASS |
| Payment confirmation page refresh (original implementation) | PASS |
| Subsequent purchase creates new order | PASS |
| Order confirmation email delivery, reference and details | PASS |
| Account verification email delivery | PASS |
| Password reset email delivery and recovery | PASS |
| Order records accessible in Django Admin | PASS |

FEAT03 was deployed through PR #50. Production verification passed for guest/registered checkout, saved addresses and totals, Stripe payment/webhook/status, stock deduction, bag clearing, decline/cancellation and bag retention, session reuse/replacement, confirmation emails, account verification and password reset HTTPS links, responsive feedback and repeat logout.

### Order history — 2 December 2026

| Scenario | Result |
| --- | --- |
| Registered test purchase appears in history | PASS — local |
| Reference, date, status and total | PASS — local and production |
| Order details, items, quantities, prices and delivery information | PASS — local and production |
| Multiple orders and empty history | PASS — local |
| Anonymous access redirects to login | PASS — production |
| Cross-account order access returns HTTP 404 | PASS — production |
| Nonexistent order returns HTTP 404 | PASS — production |
| Guest order privacy | PASS — local |
| Responsive layouts and navigation | PASS — local and production |
| Reviewed Heroku logs: no HTTP 500 responses | PASS |

### Final refinement — 3 December 2026

| Change / scenario | Recorded result |
| --- | --- |
| ENH01 #53 interactive gallery, thumbnail selection, keyboard interaction, selected state, fallback and responsive proportions | Targeted local verification completed |
| BUG02 #57 gallery layout shift prevention | Resolved |
| ENH02 #54 responsive category navigation and existing filter integration | Targeted local verification completed |
| ENH03 #55 responsive catalogue cards, image alignment and focus presentation | Targeted local verification completed |
| BUG03 #58 restored checkout details after cancellation for guest and registered customers | Manual verification passed |
| US16 form validation feedback and preserved valid input | Local verification completed |
| Sticky navigation, mobile bag access and badge | Local verification completed |
| Toast feedback for add/update/remove/error, dismissal and direct bag link | Targeted local verification completed |
| Authentication/address page presentation and navigation | Local verification completed |
| Favicon assets / RealFaviconGenerator | Verified |
| Branded 404 page | Local behaviour verified |
| Branded 500 page | Handler response and preview verified |

Final production checks of these refinements remain pending. The 500 preview is not evidence of a deliberately triggered production server failure.

## Payment and security testing

Stripe Test Mode is used throughout. No real payments or fulfilment are performed.

| Risk / behaviour | Evidence |
| --- | --- |
| Invalid delivery or quantity data | Automated server-side validation |
| Client totals not trusted | Automated checkout total verification |
| Invalid webhook signature | Automated rejection coverage |
| Payment currency/amount validation | Automated webhook coverage |
| Duplicate webhook delivery | Automated processing/idempotency coverage |
| Insufficient stock | Automated and local manual verification |
| Competing orders for final stock | Targeted PostgreSQL verification |
| Checkout reuse and expiration | Automated coverage; reuse/replacement manually verified |
| Decline and cancellation | Local and production manual verification |
| Confirmation email only for successful order | Automated and manual evidence, including targeted concurrency scenario |
| Anonymous/customer ownership restrictions | Account and order tests, production order access checks |
| Guest order privacy | Automated and local manual evidence |
| Account deletion and retained orders | Existing account tests and acceptance review |
| Confidential files and exposed credentials | See Git credential review below |

The code review inspected CSRF protection, POST-only mutations, authentication decorators, ownership-scoped queries, Stripe signature verification and transaction handling. This is not a penetration test.

### Git credential review — 8 December 2026

| Check | Result |
| --- | --- |
| Tracked files checked against confidential filename patterns | PASS — no matches |
| `.gitignore` rules for `.env`, `env.py` and `.venv/` | PASS |
| Historical filenames across available local Git references | PASS — no matches |
| Credential scan of available Git history | PASS — 206 commits scanned; no leaks detected |

The review covered available local Git history, including remote-tracking references. No exposed credentials were detected within the scanned scope; this does not guarantee the absence of all secrets.

### Django deployment check

The initial Django deployment security check on Heroku release `v42` reported four warnings. A separate production settings check returned `DEBUG: False`.

| Warning | Outstanding hardening |
| --- | --- |
| W004 | HSTS configuration |
| W008 | Django SSL redirect configuration |
| W012 | Secure session cookie flag |
| W016 | Secure CSRF cookie flag |

These findings are retained as historical evidence of the initial production configuration.

#### Production security regression — 8 December 2026

Related Issue: FINAL01 #52, Task 4.7; assessment criterion P5.3.

The `feature/production-security` changes configure Heroku proxy HTTPS detection, HTTPS redirection, secure session and CSRF cookies, and a one-hour HSTS policy. The settings are conditional on non-debug operation outside the detected standard test commands.

The following commands were executed locally:

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
pytest
npm test
DEVELOPMENT=0 python manage.py check --deploy
git diff --check
```

| Check | Actual result |
| --- | --- |
| Python automated tests | PASS — 258 tests (9.66 s) |
| JavaScript automated tests | PASS — 10 tests, 3 suites (0.547 s) |
| Django system checks | PASS — 0 issues |
| Migration consistency | PASS — no changes detected |
| Git whitespace validation | PASS — before this documentation update |
| Local production deployment check | Four original warnings resolved; two remaining warnings, none silenced |

The latest pytest output did not separately report a subtest count. The previously recorded 24 subtests remain historical evidence.

| Warning | Local production-configuration result |
| --- | --- |
| W004 — HSTS | Resolved |
| W008 — SSL redirect | Resolved |
| W012 — Secure session cookie | Resolved |
| W016 — Secure CSRF cookie | Resolved |
| W005 — HSTS include subdomains | Remains — intentionally not enabled |
| W021 — HSTS preload | Remains — intentionally not enabled |

Subdomain enforcement and browser preload are outside the current HSTS policy. No warnings were silenced. The local deployment check does not verify actual HTTPS responses, proxy behaviour or cookie attributes on Heroku.

**Production verification pending:** merge and deploy the security changes, confirm the release and Git commit, repeat the deployment and DEBUG checks, verify HTTP-to-HTTPS redirection and HSTS headers, inspect session and CSRF cookie attributes, and perform targeted authentication and checkout checks. No production PASS is claimed for the new configuration.

## Code validation

### Python — PEP 8 and unused code

Python source files were checked using Pycodestyle 2.15.0 and Pyflakes 4.1.0, excluding generated migrations and external dependencies.

| Tool | Scope | Final result |
| --- | --- | --- |
| Pycodestyle | Python source formatting, PEP 8, 79-character line limit | PASS — no violations |
| Pyflakes | Tracked Python source, unused imports and undefined names | PASS — no findings |
| Manual review | Views, forms, models, utilities, checkout, webhooks, emails and configuration | Completed |

Four overlong password validator paths were reformatted without changing their values. An unused admin import was removed, signal registration made explicit and seven relevant model/admin/storage docstrings added. Naming, obsolete debug statements and commented-out code were reviewed. No unnecessary business-logic refactoring was introduced.

### JavaScript — JSHint

JSHint checked all six application JavaScript files using ECMAScript 2020 and browser-aware settings, including the application's shared globals.

| Source file | Static analysis |
| --- | --- |
| `static/js/bag.js` | PASS |
| `static/js/checkout.js` | PASS |
| `static/js/checkout-success.js` | PASS |
| `static/js/home.js` | PASS |
| `static/js/notifications.js` | PASS |
| `static/js/product-gallery.js` | PASS |

Final result: no findings. Manual review covered all six application scripts. Jest test files were not included in the JSHint scope; their execution results are documented separately under Automated testing. The exact JSHint version was not recorded.

### HTML and CSS

All 28 tracked HTML templates were manually reviewed, including customer accounts, authentication, products, bag, checkout, shared layout and error pages. The executable inline payment refresh script was moved into `static/js/checkout-success.js`. The JSON data block generated by `json_script` is not executable JavaScript. Searches for inline styles, style blocks and event handlers found no remaining executable inline code requiring removal.

The custom stylesheet was manually reviewed for organisation, responsive rules, duplication and unused selectors. The unused `--color-sky` token was removed. Dynamically generated notification classes were retained.

Formal W3C Nu HTML Checker and W3C CSS Validator results are **pending**, not PASS. Template source review is not a substitute for validation of rendered HTML.

### Repository and resources

Tracked files and resource references were reviewed. README illustrations, wireframes, ERD, responsive hero variants, fallback image and manifest icons have recorded references. Empty standard Django modules were retained. No obvious temporary development files were identified in Git. The S3 bucket was not comprehensively audited for obsolete objects.

### Link and Resource Verification — 8 December 2026

Related Issue: FINAL01 #52, Task 4.7; assessment criterion P5.2.

| Check | Checked | Result |
| --- | ---: | --- |
| Local documentation file references | 24 | PASS — all exist |
| Markdown anchors | 30 | PASS — all matched |
| External documentation URLs | 7 | PASS — HTTP 200 |
| Named Django URL routes | 17 | PASS — all resolved |
| Static resources referenced by template links | 6 | PASS — all found locally |
| Bootstrap CSS CDN | 1 | PASS — HTTP 200 |
| **Total** | **85** | **PASS — no failures** |

The review used targeted documentation reference checks, an inventory of double-quoted `href` attributes in tracked HTML templates, Django URL reversal with representative arguments, static file finders and HTTP requests. Markdown anchor matching used simplified heading rules. External URL checks excluded fenced code examples. No obvious broken or empty links were identified in the reviewed template inventory.

No application code changes or additional automated tests were required. URL reversal does not establish page accessibility or correct navigation for every customer state; local static file discovery does not establish S3 delivery. Final production navigation and representative asset delivery checks remain pending.

## Responsive design and accessibility

On 8 December 2026, 34 production interface screenshots were collected and converted to WebP for the [User Stories](README.md#user-stories-and-prioritisation) section, including six mobile views. These illustrate the interface and do not independently establish accessibility, ownership, persistence or payment correctness. No additional decline screenshot is required for this documentation batch; existing decline evidence is retained.

The original desktop, tablet and mobile wireframes were compared with the implemented home, catalogue, PDP, bag, checkout, payment status pages, profile and shared navigation/footer. The profile and shared navigation/footer visual review explicitly included desktop, 768px tablet and 440px mobile. Task 4.5 visual wireframe comparison is complete, with all nine reviewed pages or components recorded as PASS. Significant design differences and their rationale are documented in [README.md](README.md#final-wireframe-review-summary). These results do not close US17 or establish final production responsive or accessibility compliance.

Catalogue accessibility review confirmed associated search/category labels, alternative text and semantic structure by inspection. Targeted gallery keyboard interaction, visible focus styling, accessible notification controls and form error associations were reviewed during refinement. Lighthouse accessibility scores are recorded below. Comprehensive keyboard navigation, WAVE, cross-browser and production responsive testing are pending.

### Browser Compatibility

Final Chrome, Safari and Firefox verification remains pending; no completed browser matrix is claimed.

## Performance testing

### Lighthouse — 3 December 2026

Localhost (`127.0.0.1:8000`) with S3 asset delivery; recorded individual runs, not production measurements.

| Page / device | Performance | Accessibility | Best Practices |
| --- | ---: | ---: | ---: |
| Home mobile — before | 80 | 100 | 100 |
| Home mobile — after | 96 | 100 | 100 |
| Home desktop — after | 99 | 100 | 100 |
| Products mobile — after | 93 | 100 | 100 |

Initial mobile metrics: FCP 1.6 s, LCP 5.3 s, TBT 0 ms, CLS 0, Speed Index 1.6 s. Intermediate post-optimisation mobile homepage score: 95. Final recorded improvement: 16 points. SEO was not included in supplied reports. Scores vary between runs.

| Asset | Before | After |
| --- | ---: | ---: |
| Logo | 226.1 KiB | 15.2 KiB |
| Inter font | 344 KiB | 187 KiB |
| Hero | 213.7 KiB | 27 / 75.9 / 131.4 KiB responsive variants |
| Accessories | 41.4 KiB | 13.6 KiB |
| Boards | 34.5 KiB | 11.9 KiB |
| Kites | 25.6 KiB | 8.7 KiB |

Chrome DevTools Network confirmed successful asset delivery; recorded desktop run: 15 requests, approximately 429 kB transferred, 692 kB resources, load 894 ms and finish 969 ms. These are observations from one network run, not controlled performance benchmarks.

Local audit screenshot repository paths have not been established.

### Production Lighthouse — 3–4 December 2026

Audits were performed using Chrome DevTools Lighthouse against the deployed Heroku application over HTTPS. Most audits used an authenticated session; the replacement mobile checkout audit used a guest session, while the desktop checkout evidence shows an authenticated session. The bag and checkout contained three products. Device modes are identified by the Lighthouse report previews.

| Page | Device | Performance | Accessibility | Best Practices | Evidence |
| --- | --- | ---: | ---: | ---: | --- |
| Homepage | Mobile | 91 | 100 | 100 | [Screenshot](assets/testing/lighthouse-home-mobile.webp) |
| Homepage | Desktop | 99 | 100 | 100 | [Screenshot](assets/testing/lighthouse-home-desktop.webp) |
| Product catalogue | Mobile | 93 | 100 | 100 | [Screenshot](assets/testing/lighthouse-products-mobile.webp) |
| Product catalogue | Desktop | 94 | 100 | 100 | [Screenshot](assets/testing/lighthouse-products-desktop.webp) |
| Product detail | Mobile | 95 | 96 | 100 | [Screenshot](assets/testing/lighthouse-pdp-mobile.webp) |
| Product detail | Desktop | 99 | 96 | 100 | [Screenshot](assets/testing/lighthouse-pdp-desktop.webp) |
| Customer profile | Mobile | 97 | 95 | 100 | [Screenshot](assets/testing/lighthouse-account-mobile.webp) |
| Customer profile | Desktop | 100 | 96 | 100 | [Screenshot](assets/testing/lighthouse-account-desktop.webp) |
| Shopping bag | Mobile | 96 | 100 | 100 | [Screenshot](assets/testing/lighthouse-bag-mobile.webp) |
| Shopping bag | Desktop | 98 | 100 | 100 | [Screenshot](assets/testing/lighthouse-bag-desktop.webp) |
| Checkout | Mobile | 96 | 100 | 100 | [Screenshot](assets/testing/lighthouse-checkout-mobile.webp) |
| Checkout | Desktop | 98 | 100 | 100 | [Screenshot](assets/testing/lighthouse-checkout-desktop.webp) |

Production Lighthouse audits (3–4 December 2026) covered six pages in mobile and desktop modes: Performance 91–100, Accessibility 95–100 and Best Practices 100 in all 12 runs. SEO was not audited. Profile and product detail accessibility findings require detailed review; the summary screenshots do not identify their causes. These are individual lab measurements, not comprehensive accessibility certification or proof of payment functionality. The deployment revision was not recorded in the screenshots.

All 12 Lighthouse evidence images use optimised WebP format with original dimensions retained. The current evidence set totals approximately 1,049.7 KiB. Review profile and checkout evidence before publication to ensure no real personal information or active credentials are exposed.


### Inter font verification

Inter font verification (8 December 2026) — PASS. FontTools inspection confirmed a reduction from 343.98 KiB to 186.61 KiB (157.38 KiB; 45.75%), from 2,852 to 790 Unicode characters and from 2,937 to 1,662 glyphs. All selected required characters, including `£`, passed. Both variable axes (weight 100–900 and optical size 14–32) and their defaults were preserved. Copyright and embedded SIL Open Font License 1.1 metadata were retained. The accompanying licence permits modification and redistribution and does not specify a Reserved Font Name. CSS retains `font-display: swap` and weight 100–900. Character verification was limited to the selected character set.

## Deployment and storage verification

| Date / stage | Recorded verification |
| --- | --- |
| 9 Nov | Heroku build, Gunicorn startup, web dyno, 127 collected static files, S3 static delivery and admin CSS passed |
| 10 Nov | Admin image upload, S3 storage, generated media URL, image retrieval, thumbnail, primary switching and continued static delivery passed; primary deletion automated |
| 12 Nov | Catalogue deployed and verified |
| 17 Nov | PDP deployed and verified, release v21 |
| 23 Nov | Shopping bag deployed and verified, PR #45 |
| 25 Nov | Accounts deployed and verified |
| 1 Dec | Checkout, Stripe and SMTP deployed and verified, PR #50 |
| 2 Dec | Order history deployed and verified |
| 3 Dec | Final refinement merged via PR #59, `bff3673`; final production verification pending |
| 4 Dec | Final code-quality changes merged via PR #60 and successfully deployed to Heroku release v42 (`962c7670`); release and Git commit match verified |

### Production Release Verification

The Heroku code release deployed on 4 December 2026 was checked against the local Git repository on 8 December 2026.

| Item | Result |
| --- | --- |
| Heroku application | `kitesurf-store` |
| Heroku release | `v42` |
| Deployment date | 4 December 2026, 00:51 UTC |
| Git branch | `main` |
| Git commit SHA | `962c767078f5068a715417961a3177902216dd31` |
| Deployed commit | `962c7670` |
| Working tree | Clean |
| Release and Git commit match | **PASS** |

The verification confirmed that Heroku release `v42` corresponds to the verified commit on the `main` branch following the merge of PR #60.

Final code-quality changes were successfully deployed to production. Release v43 subsequently changed configuration only; the recorded deployed code remains `962c7670`.

S3 static cache policy `public, max-age=86400` was confirmed in Django storage configuration. The cache policy was applied to existing static assets. The logo subsequently returned HTTP 200 with the expected cache header, content type and length. Other representative asset headers and the new checkout-success script delivery remain to be confirmed. The media prefix was not targeted. No comprehensive S3 cleanup was performed.

FEAT03 logs contained four successful webhook HTTP 200 responses and no HTTP 500 responses. Two logout requests returned HTTP 403; repeat logout verification passed, but the original cause was not established. Historical `/favicon.ico` HTTP 404 responses preceded the favicon refinement.

### AWS environment configuration — 8 December 2026

The S3 bucket name and region were moved from hardcoded settings to required environment variables when AWS storage is enabled. Local Django settings resolved the expected bucket, region, static URL and media URL. Both variables were confirmed on Heroku; adding them created configuration-only release `v43`.

The existing Python regression suite passed (258 tests and 24 subtests in 9.53 seconds), Django reported no system check issues and no migration changes were detected. No additional tests were introduced. Deployment and production verification of the updated source configuration remain pending.

## Defects and regression testing

| Issue | Defect | Resolution / evidence |
| --- | --- | --- |
| #37 | Multiple primary images and save-order uniqueness errors | Custom inline validation and save logic; regression tests for both switching orders |
| #41 / PLAN08 | No-primary image fallback | First available image fallback; regression tests passed |
| #56 / BUG01 | Duplicate checkout submission | Submission guard; existing Jest coverage |
| #57 / BUG02 | Gallery layout shift | Stable responsive image container; targeted manual verification |
| #58 / BUG03 | Delivery details lost after cancellation | Session-associated order details restored; guest and registered manual verification |
| FINAL01 #52 | Executable inline payment refresh JavaScript | External script, updated Django assertions and three Jest tests; final regression passed |

The final code-quality review also removed unused imports and a CSS token and corrected Python formatting. These are maintenance findings, not newly discovered functional defects.

## Known limitations

- Pending orders do not reserve stock before payment. Insufficient stock after payment requires handling; automatic refunds are not established by the recorded tests.
- Abandoned sessions are not automatically expired in the local database through webhook events. Session reuse is not comprehensive protection against simultaneous submissions. Dedicated checkout rate limiting and asynchronous payment methods are outside scope.
- Historical orders retain checkout personal information after account deletion. No automatic retention expiry is implemented.
- The four original deployment warnings are resolved locally; W005 and W021 remain intentionally. The new security configuration has not yet been verified on Heroku.
- Static filenames are not content-versioned; browser caching may retain older assets for up to 24 hours.
- Price sorting, related products and Google sign-in are deferred enhancements, not failed in-scope tests.
- No exhaustive coverage, load testing, penetration testing or accessibility compliance claim is made.

## Outstanding final verification

The following verification checklist is carried forward from FINAL01 #52 into FINAL02. Checked items record completed historical work. Existing development evidence should be reused rather than repeating tests unnecessarily.

- [ ] Task 4.7 mandatory requirements review.
- [x] Integration and production deployment of final code-quality changes via PR #60.
- [x] Production release verification: Heroku v42 matches Git commit `962c7670` on the `main` branch.
- [x] Confirm `DEBUG=False` on Heroku release v42 before security hardening.
- [x] Complete local production security configuration and regression checks (258 Python tests and 10 JavaScript tests).
- [ ] Merge and deploy security changes; verify the new release and commit, DEBUG, deployment checks, HTTPS redirection, HSTS and secure cookies.
- [x] Review Git history for exposed credentials and record actual findings (206 commits scanned; no leaks detected).
- [x] Complete targeted P5.2 link and resource verification (85 checks passed).
- [x] Document the P5.6 Heroku deployment procedure, including Neon, migrations, S3, Stripe and SMTP. Fresh deployment of the guide has not been independently verified.
- [ ] Verify delivery of the external checkout-success script and pending-page refresh in a browser after extraction.
- [ ] Final production functional checks where evidence gaps remain, including refinement behaviour and US17.
- [ ] Production responsive checks across relevant pages and viewport sizes.
- [ ] Cross-browser verification in Chrome, Safari and Firefox.
- [ ] WAVE and comprehensive keyboard accessibility verification.
- [ ] W3C rendered HTML and CSS validation.
- [x] Representative production Lighthouse mobile and desktop audits (12 reports).
- [ ] Review detailed accessibility findings and SEO/noindex configuration as appropriate.
- [x] Inter font licence, selected required characters, variable font axes and metadata verification.
- [ ] Representative S3 cache headers verification in the final production environment.
- [ ] Review screenshots for real personal information and active credentials; complete remaining evidence and QA01 closure.

**Current conclusion:** Final local automated regression and source-quality checks passed on 4 December 2026. The subsequent security configuration regression passed on 8 December 2026, with 258 Python tests and 10 JavaScript tests. The new security configuration remains pending production deployment and verification. Targeted P5.2 link and resource verification on 8 December 2026 passed all 85 checks. Historical feature-level manual and deployment verification is consolidated above. Final production QA and formal validation remain outstanding; this document will be extended with actual results when those checks are performed.

## Testing Summary

| Area | Recorded status |
| --- | --- |
| Python automated tests | PASS — 258 |
| Python subtests | PASS — 24 (4 December) |
| JavaScript automated tests | PASS — 10, 3 suites |
| Python and JavaScript source checks | PASS |
| Link and resource verification | PASS — 85 checks |
| Manual functional and payment testing | Historical evidence recorded; final production checks pending |
| HTML and CSS validation | Final verification pending |
| Responsive and browser compatibility | Final verification pending |
| Accessibility | Targeted evidence recorded; final WAVE and keyboard checks pending |
| Lighthouse | 12 production audits recorded |
| Security | Local regression passed; production verification pending |
| Final deployment | Pending |

**Overall status:** Core development testing is complete; final production QA and submission verification remain outstanding.
