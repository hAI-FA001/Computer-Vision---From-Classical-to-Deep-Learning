b = imread('bottles.jpg');
% low threshold
bL = im2bw(b, 0.2);
% high threshold
bH = im2bw(b, 0.7);
% subtracting gives middle region (b/w low and high)
% low thresh = entire bottle segmented, high thresh = only unfilled part of bottle segmented
% so this gives only the liquid
L = (bL - bH);

L1 = medfilt2(L, [9 9], 'symmetric')

subplot(2,3,1), imshow(b), title('Bottles'),
subplot(2,3,2), imshow(bL), title('Liquid White'),
subplot(2,3,3), imshow(bH), title('Liquid Black'),
subplot(2,3,4), imshow(L), title('Liquid with noise'),
subplot(2,3,5), imshow(L1), title('Pure Liquid')
