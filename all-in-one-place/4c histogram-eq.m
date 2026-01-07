f = imread("pollen.png")
h = histeq(f)

subplot(2,2,1), imshow(f),
subplot(2,2,2), histogram(f)
subplot(2,2,3), imshow(h)
subplot(2,2,4), histogram(h)
