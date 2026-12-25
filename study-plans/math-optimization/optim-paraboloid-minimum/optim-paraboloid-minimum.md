# Minimum of an Axis-Aligned Paraboloid

With two adjustable parameters, a loss can be drawn as a surface. The coordinates $x$ and $y$ specify a choice of parameters, and the height above them gives the loss. An **axis-aligned paraboloid** lets us understand the surface by looking at one coordinate at a time.

## Two slices through the surface

The height $f(x,y)$ is the sum of an $x$ term, $ax^2+cx$, a $y$ term, $by^2+dy$, and a constant $e$.

Hold $y$ fixed and move along $x$. The terms involving only $y$ contribute a constant height to this slice. Its bend comes from $a$ and its tilt from $c$. Every parallel slice has its bottom at the same $x$ coordinate.

The same reasoning applies along $y$, with $b$ and $d$ controlling the shape of the slice. The constant $e$ shifts the entire surface vertically. A term like $xy$ would change the slope along $x$ as $y$ changes, coupling the two choices.

## The gradient records both slopes

Each slice has a slope called a **partial derivative**. Together these two slopes form the gradient. At the bottom both vanish, since a nonzero slope along either axis would give us a way to move downhill.

Here $a$ and $b$ are positive, so moving away from the bottom along either coordinate adds to the loss. Moving along both at once adds the two increases together.

## Equal moves can have different costs

Consider a surface with a base height of $1$. Add $(x+2)^2$ for the horizontal displacement and $4(y-3)^2$ for the vertical displacement.

At $(-2,3)$ both squares vanish and the height is $1$. Moving one unit along $x$ adds $1$, taking the height to $2$. Moving one unit along $y$ from the center adds $4$, taking it to $5$.

A model with this loss is more sensitive to changes in its second parameter. This difference in curvature matters when choosing how far to step during training.