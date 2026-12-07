import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs('/output', exist_ok=True)
shutil.copy(os.path.join(here, 'entry.png'), '/output/entry.png')
