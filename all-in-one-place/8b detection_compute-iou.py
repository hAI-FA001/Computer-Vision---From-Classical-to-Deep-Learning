def calc_iou(box1, box2):
    x1_min, y1_min, x1_max, y1_max = box1
    x2_min, y2_min, x2_max, y2_max = box2

    intersection_x_min = max(x1_min, x2_min)
    intersection_y_min = max(y1_min, y2_min)
    intersection_x_max = min(x1_max, x2_max)
    intersection_y_max = min(y1_max, y2_max)

    if intersection_x_max > intersection_x_min and intersection_y_max > intersection_y_min:
        intersection_area = (intersection_x_max - intersection_x_min +1) * (intersection_y_max - intersection_y_min +1)
    else:
        intersection_area = 0
    
    box1_area = (x1_max - x1_min +1) * (y1_max - y1_min +1)
    box2_area = (x2_max - x2_min +1) * (y2_max - y2_min +1)

    union_area = box1_area + box2_area - intersection_area

    iou = intersection_area / union_area if union_area != 0 else 0

    return iou


box1 = [6,6, 8,8]
box2 = [6,6, 8,8]
iou = calc_iou(box1, box2)
print(f'IoU: {iou}')
