
% image negative

f = imread("xray.png")
g = imcomplement(f)
imshow(f), figure, imshow(g)



% log transformation

f = imread("spectrum.png")
% c is 1 here
g = im2uint8(mat2gray(log(1+double(f))))
imshow(f), figure, imshow(g)



% power-law transformation

f = imread("xray.png")
g = imadjust(f, [], [], 0.5)
imshow(f), figure, imshow(g)
