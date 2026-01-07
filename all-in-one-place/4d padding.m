f = [1 2; 3 4]

% pad with zeros
fp = padarray(f, [2 2], 0)

% reflects/mirrors it
fp = padarray(f, [2 2], 'symmetric')

% extends the values on the boundary
fp = padarray(f, [2 2], 'replicate')

% cycles through the value (look at each col)
% 2  1 2  1 2
% 4  3 4  3 4
% 2 |1 2| 1 2  <--- our image is in there
% 4 |3 4| 3 4
% 2  1 2  1 2
% 4  3 4  3 4
fp = padarray(f, [2 2], 'circular')
