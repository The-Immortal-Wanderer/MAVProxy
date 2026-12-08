"""Install MAVProxy and the packages its tests need, at the versions the Auracle demo uses.

In Auracle's Add repository form, put this in the Install box: python auracle_install.py
"""
import os
import subprocess
import sys

# setup.py lists this folder; it comes from a git submodule, so a plain clone lacks it.
os.makedirs(os.path.join("MAVProxy", "modules", "mavproxy_cesium"), exist_ok=True)

PACKAGES = [
    "pymavlink==2.4.50", "numpy==1.26.4", "wxPython==4.3.2", "lxml==6.2.1", "shapely==2.2.0",
    "pexpect==4.9.0", "future==1.0.0", "fastcrc==0.5.0", "pyyaml==6.0.4",
    "opencv-python==4.11.0.86", "opencv-python-headless==4.11.0.86", "matplotlib==3.11.2",
    "vtk==9.7.2", "quantized-mesh-tile==0.6.1", "pynmeagps==1.2.0", "pyserial==3.5",
    "prompt_toolkit==3.0.53", "requests==2.34.2", "defusedxml==0.7.1",
]
sys.exit(subprocess.call([sys.executable, "-m", "pip", "install", "-e", ".", *PACKAGES]))
