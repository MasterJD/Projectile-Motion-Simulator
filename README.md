# Projectile Motion & Landing Calculator

A Python desktop application built with Tkinter, Matplotlib, and NumPy that simulates projectile motion, calculates landing/intercept points, and visualizes trajectories with graphs and animations.

---

## Features

- Projectile motion simulation
- Animated projectile movement
- Landing/intercept point calculator
- Slope and line visualization
- Parabolic trajectory graph
- Interactive GUI built with Tkinter
- Graph plotting using Matplotlib
- Reset and exit functionality

---

## Technologies Used

- Python 3
- Tkinter
- Matplotlib
- NumPy
- Math

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/projectile-motion-calculator.git
cd projectile-motion-calculator
```

### 2. Install dependencies

```bash
pip install matplotlib numpy
```

Tkinter is included with most Python installations.

---

## Running the Application

Run the Python file:

```bash
python App.py
```

---

## User Inputs

The application requires:

| Input | Description | Example |
|---|---|---|
| Angle | Launch angle in degrees | `45` |
| Velocity | Initial velocity | `20` |
| Coordinate 1 | First point `(x,y)` | `5,5` |
| Coordinate 2 | Second point `(x,y)` | `10,2` |

---

## Application Functions

### Calculate Landing

Calculates:

- Projectile landing point
- Slope between coordinates
- Intercept coordinates

Results displayed include:

- Angle
- Velocity
- Slope
- PX (X Position)
- PY (Y Position)

---

### Motion Simulator

Animates projectile motion using Matplotlib animation tools.

The simulator displays:

- Projectile trajectory
- Real-time projectile movement
- Intercept point
- Slope line

---

### Parable Chart

Displays:

- Projectile parabola
- Coordinate points
- Slope line
- Intercept point

---

## Known Issues

### `ValueError: math domain error`

This happens when a negative value is passed into:

```python
math.sqrt()
```

Usually caused by:

- Impossible projectile parameters
- Invalid angle/velocity combinations
- Coordinate setups producing negative discriminants

---

### `OSError: 'seaborn' is not a valid package style`

Fixed by replacing:

```python
plt.style.use('seaborn')
```

with:

```python
plt.style.use('ggplot')
```

or:

```python
plt.style.use('seaborn-v0_8')
```

---

## Project Structure

```text
App.py
README.md
```

---

## Example Screenshot

Features include:

- Interactive GUI
- Animated projectile
- Physics calculations
- Graph visualization

---

## Physics Concepts Used

This project uses:

- Projectile motion equations
- Gravity calculations
- Linear equations
- Slopes/intercepts
- Trigonometric functions

Examples:

:contentReference[oaicite:0]{index=0}


::contentReference[oaicite:1]{index=1}


---

## Future Improvements

- Better input validation
- Error handling improvements
- Dark/light themes
- Real-time graph updates
- Multiple projectile simulations
- Better UI layout
- Save/export graphs

---

## Author

Created as a physics/projectile motion simulation project using Python.

---

## License

This project is open-source and free to use for educational purposes.