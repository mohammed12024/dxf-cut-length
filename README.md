# DXF Cut Length

Measure the total path length on one DXF layer. This is a small command-line tool for signage shops and CAD users who want to check a drawing before estimating cutting work.

## Run the example

With Python 3.10 or newer installed, run these commands in the project folder:

    python -m pip install -r requirements.txt
    python cut_length.py examples/plate.dxf --layer CUT

The sample is a 100 × 50 mm plate with a circular hole of radius 10 mm. The outside edge measures 300 mm and the hole adds about 62.832 mm. The tool reports 362.832 mm in total.

## Workshop example: IVORY 160 cabinet door

`J04-L_R01.dxf` is the left door profile from the IVORY 160 shoe cabinet and bench. Revision R01 gives the nominal outline before finish allowances and hinge drilling. The measurement covers one door. With the workshop DXF saved locally, run the command below from the project directory, substituting its path.

```sh
python cut_length.py /path/to/J04-L_R01.dxf --layer PROFILE_NOMINAL
```

Observed output:

```text
PROFILE_NOMINAL: 1 entities, 1903.186 Millimeters
```

The layer contains one closed polyline. The door measures 377.5 × 608 mm and has two R79 quarter-circle corners on the left. The straight segments total 298.5 + 608 + 298.5 + 450 = 1655 mm. The two arcs add 79π mm, giving **1903.186 mm** to three decimal places. This is a geometric cross-check from the drawing dimensions.

## Run it on your drawing

Replace the sample path and layer name in the command above. The tool reads entities directly on that modelspace layer. It measures LINE, ARC, CIRCLE and LWPOLYLINE entities, including closed outlines and bulge arcs. It stops if it encounters an unsupported entity on that layer. Explode any cutting blocks into a working copy and check their layers before measuring.

Lengths use the drawing's own units. Check the unit setting and a known dimension on imported files. Overlapping paths are counted separately. Kerf, lead-ins, travel moves and machine setup time are outside the estimate.

## بالعربي

الأداة بتحسب إجمالي طول مسارات القطع على طبقة واحدة في ملف DXF. شغّل المثال بالأمر اللي فوق، وبعدها بدّل اسم الملف واسم الطبقة حسب رسمتك. لو عندك مسارين فوق بعض، الاتنين هيتحسبوا. المثال تجريبي ومتاح للتعديل.

## License

MIT. See LICENSE.
