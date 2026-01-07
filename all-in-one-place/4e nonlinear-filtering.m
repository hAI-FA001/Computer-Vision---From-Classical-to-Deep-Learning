f = imread("cktboard.png")
fn = imnoise(f, 'salt & pepper', 0.2)
gm = medfilt2(fn)
gms = medfilt2(fn, 'symmetric')
imshow(f), figure, imshow(fn), figure, imshow(gm), figure, imshow(gm), figure
