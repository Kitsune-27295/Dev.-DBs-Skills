# Trigger evals for `raster-image-workflows`

## Should trigger
1. "Generate a photorealistic hero illustration for our SaaS landing page matching our brand palette."
2. "Edit this product screenshot background cleanly without distorting the UI text or proportions."
3. "Should we build this hero graphic with AI image generation, SVG, or HTML/CSS?"
4. "Create an Open Graph social preview banner image and save it in public/images/."

## Should NOT trigger (near-miss)
1. "Create a geometric architectural poster PDF with typography." -> `canvas-design`
2. "Animate a multi-part SVG character rig." -> `svg-character-animation`
3. "Generate a Draw.io XML architecture diagram." -> `diagramming-systems`
