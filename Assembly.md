# Q19  /  Single-colour assembly

Start with the bridge, pitch fork, pedestal and a sample of the eye stack. Filament settings, supports and bed adhesion depend on your printer. No AMS is required. The quantities in Print-list.csv are per finished model. Import the files one at a time in mm at 100%, keep the indicated side and use the slicer's centre and drop functions. Files retain assembly coordinates for inspection, not bed layout. Check support access before slicing.

The complete personal bill covers 90 pieces in 60 file entries. The public set supplies 84 pieces from 54 entries. The seated figure, fixed cloud support and four lab port quarters are private. The public kit requires a separate compatible torso support and electronics enclosure. No personal meshes are embedded in the public GLBs.

## Filament plan

Pink covers the head, seated body, bowl, deck, canopy and decorative limbs. Use white for the eye whites, reflections, button and clouds. Use graphite for the frames, bezel, outline, spine and mechanism. The remaining colours are ocean blue for irises, coral for paw pads and stripes, steel blue for armor, silver for caps and cyan for stripes. Use heat-qualified material for the two lamp rings. To reduce spool changes, use graphite for armor and caps, then use blue for cyan inserts. The face gradient and fine rail markings are optional paint details.

## Registration

Use straight 1.75 mm filament as loose dowels in the nominal 2.15 mm sockets. Alignment.csv gives the world coordinates and axes. Deburr, dry-fit, and shorten each piece before bonding if needed. The 32 long pieces are 8 mm each. Four 5 mm eye guides are separate. Pins register parts only and carry no structural loads. Wall thickness is limited around the upper band sockets. Never force a pin.

1. Assemble the canopy, upper band and private lab base in pairs. Join 1 to 2 and 3 to 4 along Y first. Then join the halves along X. In top view, +Y is the camera side. 1 is negative X and negative Y, 2 negative X and positive Y, 3 positive X and negative Y, 4 positive X and positive Y. The lower band is one open ring, 250.4 mm across. Check bed exclusions and brim before printing. The lower bowl, deck and lamp rings need a similar bed width.
2. Stack the rear spine from 1 at the bottom to 3 at the top. Align the wire chase. Combine rear cloud sections in the same order. Leave 0.25 mm between cloud sections. Provide mechanical retention and an independent metal load path before overhead use.
3. Use the head's two internal tabs to align the front and rear with a 0.45 mm seam. Preserve service access. Verify servo harness travel and check the new tabs with power off before bonding. The head has no final service latch.
4. Match Xminus and Xplus to the corresponding side of the shell. Place two short guides through each graphite rim and white layer into the face. Trim the guides flush with the white surface. Bond the curved blue iris over the guides and place the white glint near the upper inside area. Glint centre is at |X| 46 and Z 227 mm. The 1.2 mm layers follow the face. Use fine layers and removable support on their backs. The GLB uses the smoother original visual eyes, so the STL stack and alignment details take precedence.
5. Dry-fit the feet to the bowl, pads into the shaped foot seats and the arms and crests to the matching curved surfaces. The curved seats and dock inserts have nominal contact. Allow for sanding and adhesive thickness. Mount remaining parts using the existing bolt patterns. See the lamp and dock notes for individual fasteners. There is no new locking joint between the dock and lab enclosure.
6. Cut both lamp sheets from the DXFs. Keep structural supports, diffuser, bearings, servos, electronics and screws out of the print queue. Use Purchases.csv to identify trial and unverified items. Earlier Q15 notes are historical. Q19 replaces the old plane-cut and overlapping-eye instructions.

## Validation and credits

The mesh report lists nonmanifold edges, degenerate faces and intersections between nonadjacent triangles for each exported STL. This is a prototype, with no physical load, thermal, tolerance or powered motion qualification. Review the earlier tests in Docs. The GLB shows an illustrative ten-second sequence, with no motor commands or collision guarantees. Run the hardware-free regression tests from Companion with python test_mew.py. Keep actuation disabled during assembly.

The Microduck-derived neck fork and carrier, including the journal and later clearance reliefs, are shared under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Credit to the [Microduck replica CAD contributors](https://github.com/fanhao375/microduck-replica-cad) and Pollen Robotics. See the source notes for the commit. RinArtPoke-derived assets remain personal. Independent fan project.
