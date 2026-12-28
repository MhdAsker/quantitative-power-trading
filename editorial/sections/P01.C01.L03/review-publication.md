# Independent publication review · P01.C01.L03

Reviewer `p09_render_check` · writer `codex-editor` · 2026-12-18 · route `publication`.

The first review covered manuscript SHA-256 `ec679858d94488f3edbd4b8d99838ffde05e782e99bbf4a26f0ad380740ba182`. I inspected the actual private HTML in headless Chrome at 1440 and 420 pixels. Section 1.3, the equation, figure caption and alternative text, three exercises, bibliography links and eight rendered MathJax nodes were present at both widths. The browser reported zero unresolved internal references. [Initial browser measurements](../../../artifacts/review-p09-browser/l03-final/browser-output.json)

**L03-PUB-01 · Minor.** At 420 pixels, the worked-case table extends past the viewport and gives the page a 492-pixel scroll width. The assumed requirement is already established in the prose. Removing its repeated column, shortening case labels and using short header text should keep the signed comparison legible on a narrow screen. Repeat the browser check after rendering the revised table.

## Independent recheck · 2026-12-18

Reviewer `p09_render_check` · **publication pass** · final manuscript SHA-256 `2da5d440f8c8323321f3774a8eeaa6cadc19e8aaa345d10a4504624da27da5a0` · final chapter raw HTML SHA-256 `94e6f27acfc1d3c87ee215b847c2c7d4bca70db1b97893f7fcb8fe1f12940ec0`.

L03-PUB-01 is resolved. In the revised private HTML the two table rows fit at 1440 and 420 pixels. The narrow page scroll width is 405 pixels, and the browser detected no overflowing formula or table. The rendered section retains eight MathJax nodes, three exercises, the numbered figure and its alternative text, and working in-page references. All three of the lesson's bibliography fragments have matching entries in the rendered references page. The loaded figure matches the manuscript SVG byte for byte, SHA-256 `4b15feb4cd1ff044045c859c013553ea1b80e6e4a78b07df481f17db3405a852`. This check covers private HTML at the two tested widths. [Final private chapter](../../../artifacts/lesson-previews/p01-c01-l03-uiefr6sx/_preview/manuscript/chapters/preview-p01-c01.html#sec-p01-c01-l03) · [Final browser measurements](../../../artifacts/review-p09-browser/l03-final-compact/browser-output.json)
