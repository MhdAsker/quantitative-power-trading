# Cycle-depth aging in battery dispatch

**Source** `SRC-0304` · **Inspected** 2026-12-01 · **Review** pending independent verification. Lesson links are provisional.

Bolun Xu, Jinye Zhao, Tongxin Zheng, Eugene Litvinov and Daniel S. Kirschen. *Factoring the Cycle Aging Cost of Batteries Participating in Electricity Markets*. IEEE Transactions on Power Systems 33(2), 2248–2259 (2018), DOI 10.1109/TPWRS.2017.2733339. The substantive passages below come from the dated author version arXiv:1707.04567v2. The conference record with a different DOI is outside this note. [Author version](https://arxiv.org/pdf/1707.04567v2) · [Journal record](https://doi.org/10.1109/TPWRS.2017.2733339)

## Question and method

The paper asks how a dispatch program can represent a nonlinear, cycle-depth-dependent aging cost without doing ex-post rainflow counting inside each optimization. It assigns energy and charge/discharge variables to segments with increasing marginal cycle cost. Under its cost curve assumptions, shallower available segments are used before more expensive depth. In the formulation, the segment costs sum to a penalty applied to market revenues. Section III and the appendix link the piecewise-linear approximation to a rainflow reference. Section IV Eqs. (6)–(16) identify the objective, exclusive charge/discharge, interval balance with separate efficiencies, segment limits, total SOC, initial SOC and terminal lower bound. Equations (17)–(23) concern reserve delivery in the particular US example.

## Data and comparisons

Section V-A lists the illustrative plant and cell inputs. The battery is rated at 20 MW and 12.5 MWh with 95% efficiency in either direction and a 15%–95% SOC range. Section V-B uses SE-MASS/ISO New England prices in 2015. The scenarios distinguish an hourly day-ahead energy case from real-time energy and reserves with hourly or five-minute settlement. Dispatch uses 24-hour optimization with perfectly accurate price inputs by assumption. GAMS and CPLEX are named. Independent replication of the inputs or annual simulations was not undertaken.

Section V-C compares multiple segment counts and benchmark rainflow cost on the simulated SOC trajectory. Table I compares no aging in dispatch, a one-segment penalty and a 16-segment penalty. In the reported case, the last policy gives a higher estimated annual prorated profit than the other two in all three scenarios. The no-cost optimization can choose aggressive cycling although modeled ex-post wear then absorbs the revenue. These outputs concern a simulated asset and historical inputs. They do not measure asset revenue, warranty-grade cell life or the validity of today's German reserve requirements.

## Teaching and limits

P11.C01.L03 and P11.C02.L01–L02 can use a small synthetic dispatch to separate energy revenue, efficiency losses, calendar aging and variable cycle wear. Compare a zero cycling penalty, a fixed marginal penalty and increasing depth segments using the same signed price series. Test terminal and initial conditions before interpreting value. A book example needs independent calibration for temperature, cell type and duty cycle. Physical reserve endurance, settlement and prequalification require the applicable local rule and facility evidence. A narrow derivation and the simulator's reported values support different claim types.

**Passage trail** v2 §III, §IV Eqs. (6)–(23), §V-A–D, Table I and appendix theorems. Public reading of the author PDF does not resolve redistribution or source-market data permissions.
