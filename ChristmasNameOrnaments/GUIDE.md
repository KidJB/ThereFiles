# Name Ornaments for There.com: guide

Eight animated Christmas ornaments for Shop **Config 3C Animated**. Each one has the name travelling round it, and each comes in two sizes.

## What is in the folder

| Folder or file | What it is |
|---|---|
| `Previews` | Pictures of every design, the whole collection, and `0_Collection_moving.mp4` |
| `Names/<name>/<design>` | Finished sets to test and submit, for Jaybeh, Justin, HoodAvie and BABs |
| `Make Name Ornaments.bat` | Double-click to put any other name on any design |
| `Editions` | The master of each design: Blender file, models and pictures |
| `Name Ornaments Collection.blend` | All eight in one project. Press Space to see them move |
| `tools` | The scripts, fonts and font licences behind it all |

Every set has two models that share the same pictures:

- `m00_<design>` is the big one, about 2 m across.
- `m00_<design>_tree` is about 70 cm across, for hanging on a 5 m tree.

## Look at one in the Previewer

1. Open the There Previewer.
2. Open a `.preview` file from `Names/<name>/<design>`.
3. Check the name is moving, then walk round it.

Open the `.preview` file, not the `.model`. It fills in all the pictures and the animation for you.

If the Previewer says a texture **"is not a power of two"**, it usually means it couldn't find that picture. All the pictures here are the right size. You can also pick them by hand in the Materials menu:

| Material | Slot | Picture |
|---|---|---|
| Body | Color | `t00` |
| Body | Detail | `t04` |
| Trim | Color | `t01` |
| Name | Color | `t02` |
| Sparkle | Color | `t03` |

The `.preview` files remember where they are on your computer. If you move this folder, run `Make Name Ornaments.bat` again for that name.

## Submit one

Submit from inside the Previewer, with the `.preview` file open.

1. Check the Properties panel shows no warnings.
2. Choose **File > Submit to There**.
3. Pick the Construction Builder kit and the product **Shop Config 3C Animated**. Plain 3C has no animation, so the name would not move.
4. For the catalog picture, choose the small `c00_<design>.jpg` (190 × 135, the size the Previewer asks for). `c00_<design>_large.png` is only for you to show people.
5. Use a name and description from `CATALOG TEXT (please approve).md`.
6. Finish the form on There's developer website.

The Previewer's product list gives 2,900 Therebucks to develop and 3,900 to submit. Each name, design and size is its own item with its own fee, so check the price shown before you pay.

Names, descriptions and catalog pictures **cannot be changed afterwards**. Try one design first.

## Make another name

1. Double-click `Make Name Ornaments.bat`.
2. Type one or more names with commas between them. You see the lettering as you type.
3. Tick the designs you want, then press the button.

Names can have up to 24 characters. Narrow names appear four times round the ornament, wide ones twice. Only the name picture changes, so Blender isn't needed unless you also tick the catalog pictures. Nothing you type leaves your computer.

## What moves

| Part | Movement |
|---|---|
| Name | Once round in 24 seconds, in reading order, without a visible join |
| Body | Its pattern turns slowly while the reflections stay still (all except North Star) |
| Sparkles | Twinkle at different moments |
| North Star | Goes through gold, emerald, ruby and sapphire every 10 seconds instead of turning |

There can only move the **pictures on a surface**, not the parts of a placed object. The ornaments therefore can't swing or float by themselves.

To change the name's speed, edit the animation speed of the `Name` material in the Previewer. It is 2.5 now, and a higher number is faster.

## Sizes and limits

The limits are 900 / 450 / 225 polygons, 1600 / 800 / 400 points, 131,072 picture pixels and 4 animated surfaces.

| Design | Polygons near / middle / far | Points | Big size | Tree size |
|---|---|---|---|---|
| Royal Gold | 894 / 403 / 212 | 851 / 438 / 244 | 2.0 m, 3.5 m tall | 0.71 m, 1.25 m tall |
| Emerald Court | 890 / 440 / 201 | 1200 / 646 / 333 | 2.0 m, 3.5 m tall | 0.73 m, 1.26 m tall |
| Ruby Rhapsody | 850 / 390 / 209 | 790 / 415 / 242 | 2.0 m, 3.7 m tall | 0.74 m, 1.34 m tall |
| Diamond Dynasty | 814 / 368 / 169 | 965 / 443 / 251 | 2.0 m, 3.5 m tall | 0.71 m, 1.25 m tall |
| Midnight Luxe | 892 / 388 / 216 | 815 / 403 / 256 | 2.1 m, 3.9 m tall | 0.76 m, 1.39 m tall |
| Winter Wonderland | 900 / 412 / 214 | 913 / 449 / 244 | 2.0 m, 3.5 m tall | 0.71 m, 1.28 m tall |
| Candy Cane Christmas | 882 / 394 / 210 | 736 / 387 / 233 | 2.0 m, 3.3 m tall | 0.71 m, 1.18 m tall |
| North Star | 864 / 415 / 197 | 1126 / 561 / 379 | 2.1 m, 4.2 m tall | 0.76 m, 1.53 m tall |

Every design uses exactly 131,072 picture pixels and 3 animated surfaces.

## Change a design and export again

1. Open `Editions/<design>/m00_<design>.blend` in Blender 4.5.
2. Make your change. Keep the object called `master` and the ones under it.
3. Use your There `.model` exporter.

Export from these files, not from the collection project, which has viewing materials only.

## Not tested yet

These were checked by reading the exported files and drawing them with There's own formula. They have **not** been opened in the Previewer or seen in the game. Look at these first:

- the edges of the name against the band
- the sparkles in front of the ornament
- how high the ornament sits when you place it
