# Exercise solutions · P01.C01.L01

1. The elapsed durations are 0.25, 0.50 and 0.75 h. The interval energies are 0.50, 2.00 and 4.50 MWh. Total energy is 7.00 MWh over 1.50 h, so the full-period mean is $14/3$ MW, approximately 4.67 MW. Summing the means gives 12 MW, which has the unit of a rate. The ordinary mean is 4 MW and incorrectly gives each observation the same duration weight.
2. With 1 h of elapsed time, 500 kWh implies a 500 kW mean. With 0.50 h of elapsed time, it implies a 1,000 kW mean, equivalent to 1 MW. Neither mean identifies the instantaneous reading or peak.
3. Use `assert 0.0 * duration_hours[0] == 0.0` for the first positive duration, 0.25 h. The net energy is zero. For example, injection of 2 MW for 0.125 h followed by withdrawal of 2 MW for 0.125 h produces +0.25 and −0.25 MWh, so net energy and mean are both zero though energy crosses the boundary in both directions.
