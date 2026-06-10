def learn_theta(data, colors):

    max_blue = max(x for x, c in zip(data, colors) if c == 'blue')
    min_red = min(x for x, c in zip(data, colors) if c == 'red')
    return (max_blue + min_red) / 2


def compute_ell(data, colors, theta):

    loss = 0
    for x, c in zip(data, colors):
        if c == 'red' and x <= theta:
            loss += 1
        elif c == 'blue' and x > theta:
            loss += 1
    return float(loss)


def minimize_ell(data, colors):

    sorted_data = sorted(data)
    best_theta = sorted_data[0] - 1
    best_loss = compute_ell(data, colors, best_theta)

    for i in range(len(sorted_data) - 1):
        theta = (sorted_data[i] + sorted_data[i + 1]) / 2
        loss = compute_ell(data, colors, theta)
        if loss < best_loss:
            best_loss = loss
            best_theta = theta

    return best_theta


def minimize_ell_sorted(data, colors):

    n = len(data)

    blue_gt_theta = sum(1 for c in colors if c == 'blue')
    red_le_theta = 0

    best_loss = blue_gt_theta
    best_theta = data[0] - 1

    for alpha in range(n):
        if colors[alpha] == 'blue':
            blue_gt_theta -= 1
        else:
            red_le_theta += 1

        # invariant holds: blue_gt_theta = # blues > data[alpha]
        loss = red_le_theta + blue_gt_theta
        if loss < best_loss:
            best_loss = loss
            if alpha + 1 < n:
                best_theta = (data[alpha] + data[alpha + 1]) / 2
            else:
                best_theta = data[alpha] + 1

    return best_theta