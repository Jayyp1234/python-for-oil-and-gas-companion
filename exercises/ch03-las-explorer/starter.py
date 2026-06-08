SAMPLE_LAS = """~VERSION INFORMATION
VERS.   2.0 : CWLS LOG ASCII STANDARD - VERSION 2.0
WRAP.    NO : ONE LINE PER DEPTH STEP

~WELL INFORMATION
STRT.FT   9000.00 : START DEPTH
STOP.FT   9004.00 : STOP DEPTH
STEP.FT      1.00 : STEP
NULL.    -999.25 : NULL VALUE
WELL.   Oso-Deep 003 : WELL NAME
FLD.    OML 58 : FIELD

~CURVE INFORMATION
DEPT.FT       : 1  DEPTH
GR.GAPI       : 2  GAMMA RAY
RT.OHMM       : 3  DEEP RESISTIVITY

~A   DEPTH      GR        RT
   9000.00    35.20    44.50
   9001.00    36.10  -999.25
   9002.00    37.00    45.20
   9003.00  -999.25    46.10
   9004.00    38.50    47.00
"""


def las_summary(text):
    """
    Parse a LAS file string and return a structured summary dict.

    Required keys: well, field, start_ft, stop_ft, step_ft, null_value,
                   curves (list, excluding DEPTH), stats (per-curve dict).
    """
    # TODO
    pass


print(las_summary(SAMPLE_LAS))
