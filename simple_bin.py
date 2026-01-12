from openscad import *

cs = osuse("gridfinity-rebuilt-openscad/src/core/standard.scad")
cgru = osuse("gridfinity-rebuilt-openscad/src/core/gridfinity-rebuilt-utility.scad")
cgrh = osuse("gridfinity-rebuilt-openscad/src/core/gridfinity-rebuilt-holes.scad")
cb = osuse("gridfinity-rebuilt-openscad/src/core/bin.scad")
cc = osuse("gridfinity-rebuilt-openscad/src/core/cutouts.scad")
hgh = osuse("gridfinity-rebuilt-openscad/src/helpers/generic-helpers.scad")
hg = osuse("gridfinity-rebuilt-openscad/src/helpers/grid.scad")
hge = osuse("gridfinity-rebuilt-openscad/src/helpers/grid_element.scad")


fa = 4
fs = 0.25

gridx = 3
gridy = 2
gridz = 6

half_grid = False

gridz_define = 0
height_internal = 0
enable_zsnap = False
include_lip = True

divx = 1
divy = 1
depth = 0

cut_cylinders = False
cd = 10
c_chamfer = 0.5

style_tab = 1
place_tab = 0
scoop = 1

only_corners = False
refined_holes = True
magnet_holes = False
screw_holes = False
crush_ribs = True
chamfer_holes = True
printable_hole_top = True
enable_thumbscrew = False

hole_options = cgrh.bundle_hole_options(refined_holes, magnet_holes, screw_holes, crush_ribs, chamfer_holes, printable_hole_top)

bin1 = cb.new_bin(
    grid_size = [gridx, gridy],
    height_mm = cgru.height(gridz, gridz_define, enable_zsnap),
    fill_height = height_internal,
    include_lip = include_lip,
    hole_options = hole_options,
    only_corners = only_corners or half_grid,
    thumbscrew = enable_thumbscrew,
    grid_dimensions = [i / (2 if half_grid else 1) for i in cs.GRID_DIMENSIONS_MM]
)

# echo(str(
#     "\n",
#     "Infill Dimensions*: ", bin_get_infill_size_mm(bin1), "\n",
#     "Bounding Box: ", bin_get_bounding_box(bin1), "\n",
#     "  *Excludes Stacking Lip Support Height (if stacking lip enabled)\n",
# ));
# echo("Height breakdown:");
# pprint(bin_get_height_breakdown(bin1));


depth_real = cc.cgs(height=depth)['z']

subdivide_children = cc.cut_chamfered_cylinder(cd/2, depth_real, c_chamfer) if cut_cylinders else cc.cut_compartment_auto(
        cc.cgs(height=depth),
        style_tab,
        place_tab != 0,
        scoop,
    )


subdivide = cb.bin_subdivide(
    bin1,
    [divx, divy],
    subdivide_children
    )
cb.bin_render(bin1, subdivide).show()
