import lasio
import io
import pandas as pd  # las.df() builds a pandas DataFrame under the hood

LAS_TEXT = """~VERSION INFORMATION
 VERS.   2.0 : CWLS LOG ASCII STANDARD - VERSION 2.0
 WRAP.   NO  : ONE LINE PER DEPTH STEP
~WELL INFORMATION
 WELL.  OD-007 : Well Name
 FLD.   OML 58 : Field Name
 COMP.  NATIONAL PETRO : Company
 SRVC.  SCHLUMBERGER : Service Company
 DATE.  10-FEB-2025 : Log Date
 STRT.  9000.000 : START DEPTH (FT)
 STOP.  9005.500 : STOP DEPTH (FT)
 STEP.  0.500 : STEP (FT)
 NULL.  -999.2500 : NULL VALUE
~CURVE INFORMATION
 DEPT.FT   : Depth
 GR  .GAPI : Gamma Ray
 RT  .OHMM : Deep Resistivity
 RHOB.G/CC : Bulk Density
 NPHI.V/V  : Neutron Porosity
~A  DEPT       GR       RT      RHOB    NPHI
 9000.000   92.0     2.1     2.49    0.31
 9000.500   95.5     1.9     2.51    0.33
 9001.000   88.0     2.4     2.47    0.29
 9001.500   44.0    18.5     2.32    0.16
 9002.000   39.5    25.0     2.29    0.14
 9002.500   41.0  -999.25    2.30    0.15
 9003.000   38.0    31.0     2.28    0.13
 9003.500   47.0    15.0     2.34    0.17
 9004.000   90.0     2.2     2.50    0.32
 9004.500   96.0     1.8     2.52    0.34
 9005.000   93.0     2.0     2.49    0.31
 9005.500   91.0     2.3     2.48    0.30
"""


def header_info(las):
    """Dict: well, field, start_ft, stop_ft, step_ft."""
    # TODO
    pass


def curve_mnemonics(las):
    """List of curve mnemonics, including the depth curve."""
    # TODO
    pass


def curve_stats(las):
    """{mnemonic: {"min","max","mean"}} for each data curve in las.df()."""
    # TODO
    pass


las = lasio.read(io.StringIO(LAS_TEXT))
print(header_info(las))
print(curve_mnemonics(las))
