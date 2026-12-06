import os


YEAR = "2026"
DATE = "03"
NAME = "Foggy Forest"


combinationname = YEAR + "-" + DATE + "-" + NAME.replace(" ", "_")


os.mkdir(YEAR + "/"+ combinationname)
with open(YEAR + "/"+ combinationname+ "/"+ combinationname +".txt", "a") as ftxt:
    pass

with open(YEAR + "/"+ combinationname+ "/"+ combinationname +".py", "a") as fpy:
    fpy.write("with open(r'"+ YEAR + "/"+ combinationname +"/"+ combinationname +".txt'" +") as f:"+ "\n")
    fpy.write("    lines = f.read().splitlines()"+ "\n")
    fpy.write("    print(lines)"+ "\n")


