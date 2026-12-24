# Minimum of a Univariate Quadratic

Suppose a model predicts the same number for every observation. If you measure the sum of squared errors, the loss is a quadratic function of that one prediction. The **minimizer** is the prediction you would use, and the **minimum value** tells you how much error remains.

## The slope changes sign at the bottom

A quadratic in one variable has the form $f(x)=ax^2+bx+c$.

Here $x$ is the quantity you can change. The coefficient $a$ controls how sharply the curve bends, $b$ contributes a constant tilt, and $c$ is the height at $x=0$.

The derivative measures how fast the height changes as you move to the right. The squared term contributes $2ax$ to the slope, the linear term contributes $b$, and the constant contributes nothing.

When $a$ is positive, the slope increases steadily. It crosses zero exactly once. To the left of that point the curve falls, and to the right it rises. That makes the bottom the lowest point on the entire curve.

## Two observations leave some error

Consider observations of $3$ and $5$. A shared prediction of $3$ gets the first one right and misses the second by $2$, giving a total squared error of $0^2+2^2=4$.

At a prediction of $4$, each error has magnitude $1$. The total falls to $2$. Moving a distance $h$ away from $4$ changes the two squared errors to $(1+h)^2$ and $(h-1)^2$. Their linear terms cancel, leaving a total of $2+2h^2$.

Every nonzero move increases the loss. The best prediction is $4$, even though the lowest loss is $2$. Adding a constant cost to every prediction would raise that loss by the same amount everywhere and leave the best prediction unchanged.