CCR-032W Cross Country Racers Winner's Trophy
=============================================
The individual, engraved version of the CCR-032 ceremony trophy: same design, built 1.60 m tall so the flame tips
reach a There avatar's chest (the ceremony trophy is 2.9 m). One copy per winner, each with the name on its plaque.

  Named/<Name>/    one finished copy per winner: m00_xcrwinner.model + .preview, the .blend, textures t00-t03,
                   specs.json and the catalog pictures c00_xcrwinner.jpg (190 x 135) and c00_xcrwinner_large.png.
                   Folder names drop leading underscores (___JESS is in Named/JESS); the plaques keep them.
  Winners.txt      the 25 names, exactly as engraved.
  (this folder)    the plain copy reading YOUR NAME HERE, as a template.

Size 108 x 66 x 160 cm. Shop Config 3C: 868 / 444 / 221 triangles, 94,208 texture pixels, 4 materials, 12 collision polygons.
Status: built and checked by script against the 3C limits. NOT yet tested in the There Previewer or in-game.

To add a winner (from CCR_Gear_Garage/tools):
  python run.py xcrwinner --name "NEWNAME" paint build
  python gnamed.py xcrwinner names.txt          (a text file with the new name(s), one per line: catalog pictures)
