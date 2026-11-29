# Reading the moving picture

Each point is a probability distribution on four states. The center represents (1/4,1/4,1/4,1/4). The three plotted coordinates are coefficients along the orthonormal vectors (1,−1,−1,1)/2, (1,1,−1,−1)/2 and (1,−1,1,−1)/2. The first coordinate runs along the green fixed segment. Every step solves the four stationary equations for the actual kernel and plots the resulting numerical distribution.

![Rotating trajectories in the probability simplex](guide.gif)

Open [the standalone interactive view](explore.html) locally to rotate the axes and step through 26 iterations. Both the trajectories and drawing code are embedded in that HTML file. To rebuild both views with Python and Pillow, run `python3 make_guide.py --font /path/to/font.ttf` in this directory. The numbers in the picture are illustrative floating-point calculations. The paper and exact verifier establish the mathematical results.
