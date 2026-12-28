# Independent citation review · P01.C01.L03

Reviewer `p09_render_check` · writer `codex-editor` · 2026-12-18 · route `citation_evidence`.

Reviewed manuscript SHA-256 `e56c6b95cfa30788fe40f115b554767f21a8da50552515f1dff8af3af52257d9`. **Verdict: pass with two minor citation fixes for recheck.** The current repository citation check resolves all keys. I inspected the sources independently and matched them to the manuscript's actual language.

- The Bundesnetzagentur 2021 SMARD article and ENTSO-E's 28 May 2019 FAQ support the German and Continental Europe nominal 50 Hz target and the ordinary meaning of synchronous interconnection, with the nominal reference distinct from the example's initial excursion. [SMARD system-frequency discussion](https://www.smard.de/en/electricity-market-explained-generation-and-consumption-204522) · [ENTSO-E 2019 FAQ](https://www.entsoe.eu/news/2019/05/28/entso-e-technical-report-on-the-january-2019-significant-frequency-deviations-in-continental-europe/)
- ENTSO-E's 27 February 2013 supporting document §§3.7–3.7.1 discusses initial frequency-response direction, the role of synchronously rotating machines and factors affecting the size of the excursion. The manuscript treats it as an engineering source. Section 5.2, printed p. 29, explicitly identifies continuous balance between generation and demand as the goal of frequency control. [Response discussion](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/resources/OS_NC/130227-AS-NC_OS_Supporting_Document_final_.pdf#page=16) · [Frequency control management](https://eepublicdownloads.entsoe.eu/clean-documents/pre2015/resources/OS_NC/130227-AS-NC_OS_Supporting_Document_final_.pdf#page=29)
- The hypothetical amounts, signs, durations and accounting sums are clearly authored calculations. Commercial terms are general. No legal price, settlement-period length or obligation is asserted.

| ID | Severity | Finding and correction |
|---|---|---|
| L03-CITE-01 | Minor | The SMARD and §5.2 citations follow the sentence that contrasts physical operating time scale with settlement. Attach the sources directly to the continuous-balancing claim. Keep the accounting comparison in the author's general framing. |
| L03-CITE-02 | Minor | Local transient frequency differences are physically supported but are outside the passages cited in the same paragraph. Omit the sentence to keep the paragraph focused, or cite the direct engineering passage and record it in the packet. [ENTSO-E, Future system inertia, §2.3, p. 9](https://eepublicdownloads.entsoe.eu/clean-documents/Publications/SOC/Nordic/Nordic_report_Future_System_Inertia.pdf#page=9) |

## Independent recheck · 2026-12-18

Reviewer `p09_render_check` · citation evidence **pass** · revised manuscript SHA-256 `ec679858d94488f3edbd4b8d99838ffde05e782e99bbf4a26f0ad380740ba182`.

L03-CITE-01 is resolved. The SMARD and §5.2 citations now follow the continuous-balancing claim. The following sentence introduces the interval account as general framing. L03-CITE-02 is resolved. The revised introductory paragraph states the common frequency behavior and definition supported by the cited passages, and frames the initial response in the subsequent technical discussion at the coherent-area scale. The illustrative calculations, source keys and substantive claims retain the verified scope, and `scripts/validate_citations.py` passed on the revised source.

**Final citation evidence pass.** I independently compared the private preview source against final manuscript SHA-256 `2da5d440f8c8323321f3774a8eeaa6cadc19e8aaa345d10a4504624da27da5a0`. The table now leaves its shared 100 MW requirement in the immediately preceding prose. The power values, analysis and external claims retain the same meanings and locators. Both findings remain resolved. Signed `p09_render_check`.
