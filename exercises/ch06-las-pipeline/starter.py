import lasio
import io
import pandas as pd

LAS_TEXT = """~VERSION INFORMATION
 VERS.   2.0 : CWLS LOG ASCII STANDARD - VERSION 2.0
 WRAP.   NO  : ONE LINE PER DEPTH STEP
~WELL INFORMATION
 WELL.  OD-012 : Well Name
 FLD.   OML 58 : Field Name
 NULL.  -999.2500 : NULL VALUE
~CURVE INFORMATION
 DEPT.FT   : Depth
 GR  .GAPI : Gamma Ray
 RT  .OHMM : Deep Resistivity
 RHOB.G/CC : Bulk Density
 NPHI.V/V  : Neutron Porosity
 SP  .MV   : Spontaneous Potential
~A  DEPT       GR       RT        RHOB     NPHI       SP
 9200.000   85.0     3.0       2.45     0.18    -999.25
 9200.500   88.0     2.8       2.46     0.17    -999.25
 9201.000   45.0    20.0       2.31     0.16      20.0
 9201.500   42.0  -999.25      2.30   -999.25   -999.25
 9202.000   40.0    25.0       2.29   -999.25   -999.25
 9202.500   44.0    22.0       2.30     0.15      22.0
 9203.000   90.0     2.2       2.47     0.30    -999.25
 9203.500   92.0     2.0       2.49     0.31    -999.25
 9204.000   46.0    18.0       2.32     0.17      21.0
 9204.500   41.0    24.0       2.30     0.15      19.0
"""


def las_to_analysis_ready(las_text):
    """Return (cleaned_df, summary_dict)."""
    # TODO
    pass


df, summary = las_to_analysis_ready(LAS_TEXT)
print(summary)
print(df.head())
