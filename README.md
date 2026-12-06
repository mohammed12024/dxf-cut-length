# DXF Cut Length

Measure the total path length on one DXF layer. This is a small command-line tool for signage shops and CAD users who want to check a drawing before estimating cutting work.

## Run the example

With Python 3.10 or newer installed, run these commands in the project folder:

    python -m pip install -r requirements.txt
    python cut_length.py examples/plate.dxf --layer CUT

The sample is a 100 × 50 mm plate with a circular hole of radius 10 mm. The outside edge measures 300 mm and the hole adds about 62.832 mm. The tool reports 362.832 mm in total.

## Run it on your drawing

Replace the sample path and layer name in the command above. The tool reads entities directly on that modelspace layer. It measures LINE, ARC, CIRCLE and LWPOLYLINE entities, including closed outlines and bulge arcs. It stops if it encounters an unsupported entity on that layer. Explode any cutting blocks into a working copy and check their layers before measuring.

Lengths use the drawing's own units. Check the unit setting and a known dimension on imported files. Overlapping paths are counted separately. Kerf, lead-ins, travel moves and machine setup time are outside the estimate.

## بالعربي

الأداة بتحسب إجمالي طول مسارات القطع على طبقة واحدة في ملف DXF. شغّل المثال بالأمر اللي فوق، وبعدها بدّل اسم الملف واسم الطبقة حسب رسمتك. لو عندك مسارين فوق بعض، الاتنين هيتحسبوا. المثال تجريبي ومتاح للتعديل.

## License

MIT. See LICENSE.
