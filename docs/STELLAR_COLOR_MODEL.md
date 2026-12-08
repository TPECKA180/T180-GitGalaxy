# Stellar color model

Language byte counts are converted to a weighted effective Kelvin value using `src/gitgalaxy/analysis/models.py`. The map is a deliberate design mapping, not a physical claim about code. The resulting color is interpolated through warm orange, amber, warm white, blue-white and blue blackbody-inspired stops. Unknown or absent languages use a neutral white mapping. Stars never use green, purple, or acid neon colors. Star radius depends only on the unique commit count through a fixed logarithmic scale; stars and forks do not affect it.
