import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
from parametros import Parametros  # pylint: disable=wrong-import-position

print(Parametros(pipeline=True).bot_id)
