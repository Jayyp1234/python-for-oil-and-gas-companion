Temperature increases with depth at the **geothermal gradient**, typically
1.0 to 1.8 °F per 100 ft in sedimentary basins. The bottomhole
temperature (BHT) follows:

$$BHT = T_{surface} + G_T \times TVD$$

where $G_T$ is the gradient in °F/ft.

Build a temperature profile for a Niger Delta well:

- Surface temperature: **80 °F**
- Gradient: **1.4 °F per 100 ft** (so `0.014` °F/ft)
- Depths from **0 to 15,000 ft** in **500-ft steps**

Compute and plot:

1. `depths`: a NumPy array of those depths (31 points from 0 to 15,000).
2. `temps_f`: temperature at each depth in **°F**.
3. `temps_c`: same temperatures converted to **°C** using $C = (F - 32) \times 5/9$.
4. `depth_300f`: the depth at which the temperature first reaches **300 °F**
   (compute analytically: solve the linear equation, don't search).
5. A matplotlib chart showing **temperature vs. depth** with depth on the
   inverted y-axis (petroleum convention). Label the axes, add a title, and
   draw a horizontal reference line at 300 °F where downhole electronics
   start to fail.

> **Think about it:** what changes about your drilling fluid choice, your
> elastomer selection, and your downhole-tool budget once you cross 300 °F?
