# Figure style guide

A figure earns its place by making a relationship inspectable that prose or a table would make harder to see. Put it near the first use of its result. State the reading task in the paragraph that introduces it, and cite the figure by its stable Quarto identifier.

## Content and provenance

- Separate physical power flow, commercial schedules, financial settlement and publication time visually in system and market diagrams. Show arrow direction, clock convention and delivery interval. Market timelines carry the applicable jurisdiction, product, venue and effective period.
- Label axes with quantities and units. Include basis, observation window, zone and sampling interval where they affect interpretation. Disclose axis breaks, transforms, uncertainty intervals, index bases and any aggregation in the caption or nearby text. Use a zero baseline for bars when length represents magnitude.
- For forecast and statistical plots, identify the decision information set, target and out-of-sample division. Explain the meaning of the interval or scenario ensemble. For decision and optimization plots, make feasible boundaries, terminal conditions and benchmark foresight explicit.
- For balances and operating schedules, distinguish power from energy, charging from discharging, and industrial baseline load from the shifted process. Show production or storage limitations when they affect the schedule.
- Classify figures as illustrative, empirical, a reproduction with rights, or an original computational result. Record underlying inputs or dataset version, script and regeneration command for computed figures. Put market publication or figure rights in the figure record and approved evidence packet.
- Prefer original drawings and vector output. Test the specific vector format in both formats. Use a high-resolution PNG when one shared asset is needed, with the original generator retained alongside it. Approve permissions and attribution before reproducing a figure.

## Page and encoding

Give related quantities consistent encodings using the [semantic palette](styles/semantic-colors.yaml). Combine color with labels, markers, distinct line styles or hatch patterns. Check legibility in grayscale and at the final PDF size. Use light horizontal guides where they help compare values. Use the same axis ranges for small multiples when comparability is the goal. The [Matplotlib style](styles/textbook.mplstyle) provides a 6.4 by 3.7 inch starting surface and 250 dpi bitmap export. Load it with `matplotlib.style.use` before drawing. Load the palette's `colors` map and map each quantity explicitly. Figures may change aspect ratio to suit the underlying geometry.

## Caption and alternative text

Use the [figure template](templates/figure-template.yaml) to record the figure's evidence, construction and accessibility. In approved lesson prose, use `fig-<lesson-id-lower-hyphen>-<slug>`. Calibration illustrations use `fig-cal-<slug>`. The caption gives the visual's question or conclusion, identifies context and identifies an illustrative basis when applicable. Write alternative text for a reader who cannot see the frame. Include the principal relation, trend, comparison or direction that the exercise or argument depends on. For complex figures, provide the quantities or longer explanation in prose or an accessible table. A meaningful legend complements direct labels.

```markdown
![Informative caption with illustrative or empirical scope](figures/plot.png){#fig-p01-c01-l01-slug fig-alt="Describe the relationship visible in the chart." width="85%"}
```

Refer to `@fig-p01-c01-l01-slug` from the explanation. Keep numbers automatic. Check rendering at a narrow HTML viewport and in the PDF, including the legend, units, contrast, unclipped elements and caption placement. Confirm that alt text reaches HTML and test the PDF's accessibility separately. [Quarto figure documentation](https://quarto.org/docs/authoring/figures.html)
