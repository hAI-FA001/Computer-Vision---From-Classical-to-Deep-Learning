I = imread("salzburg_before.png")
f = double(I)
fmin = min(min(f))
fmax = max(max(f))
g = uint8(255 * (f - fmin) / (fmax - fmin))
imshow(g)


% formula: s = T(r) = 1/(1 + (m/r)^E), where 0 < m < r
% scales to range [0 1]
f = imread("pollen.png")
fd = im2double(f)
m = mean2(fd)
g = 1./(1 + (m. / (fd + eps) ).^4)
imshow(f), figure, imshow(g)
