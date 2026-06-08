import numpy as np, pandas as pd, matplotlib

# Catch the obvious cheat of typing literal strings - the captured
# versions must equal the actual library versions.
expect(np_version, np.__version__, name="np_version matches numpy.__version__")
expect(pd_version, pd.__version__, name="pd_version matches pandas.__version__")
expect(mpl_version, matplotlib.__version__, name="mpl_version matches matplotlib.__version__")
