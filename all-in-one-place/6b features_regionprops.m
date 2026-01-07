f = [1 1 1 0 1 1 1 1 1 0; 1 1 1 0 1 1 1 1 1 0; 1 1 1 1 1 1 1 1 1 1; 1 1 1 1 1 1 1 1 1 1; 1 1 1 1 1 1 1 1 1 1] 
g = im2bw(f)
regionprops(g)
regionprops(g, 'centroid')

gp8 = bwperim(g, 8)
gp4 = bwperim(g, 4)

regionprops(g, 'perimeter')


% another one
f = [1 1 1 0 0 0 0 0; 1 1 1 0 1 1 0 0; 1 1 1 0 1 1 0 0; 1 1 1 0 0 0 1 0; 1 1 1 0 0 0 1 0; 1 1 1 0 0 0 1 0; 1 1 1 0 0 1 0 0; 1 1 1 0 0 0 0 0];
fL = bwlabel(f)
fProp = regionprops(fL, 'all')

C1 = round(fProp(1).Centroid)
A1 = round(fProp(1).Area)
P1 = round(fProp(1).Perimeter)
Circ1 = (4*A1*pi) / P1.^2

C2 = round(fProp(2).Centroid)
A2 = round(fProp(2).Area)
P2 = round(fProp(2).Perimeter)
Circ2 = (4*A2*pi) / P2.^2

% another one
I = imread('coins.jpg')
Ibw = im2bw(I)
Ibw = imfill(Ibw, 'holes')
Ilabel = bwlabel(Ibw)
stat = regionprops(Ilabel, 'centroid')
imshow(I)
hold on
for x = 1:numel(stat)
    plot(stat(x).Centroid(1), stat(x).Centroid(2), 'ro')
end
