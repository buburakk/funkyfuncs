import numpy as np


def trend(time_steps, m=1.0, n=0.0):
    """Generates a linear trend based on slope and intercept.

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param m: Slope of the trend line.
    :type m: float
    :param n: Y-intercept of the trend line.
    :type n: float
    :return: Array of values forming the trend line.
    :rtype: numpy.ndarray
    """

    return m * time_steps + n


def level(time_steps, n=0.0):
    """Generates a constant level (horizontal line).

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param n: Constant value to return.
    :type n: float
    :return: Array filled with the constant level.
    :rtype: numpy.ndarray
    """

    return trend(time_steps, 0, n)


def periodicity(time_steps,
                func,
                phase_shift=0.0,
                period=1.0):
    """Applies a periodic function to time steps with phase shift and period.

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param func: Function that defines the periodic shape.
    :type func: A callable object
    :param phase_shift: Shift along the time axis.
    :type phase_shift: float
    :param period: Duration of one complete cycle.
    :type period: float
    :return: Transformed time steps using the periodic function.
    :rtype: numpy.ndarray
    """

    time_steps = (time_steps + phase_shift) % period
    return func(time_steps)


def seasonality(time_steps,
                func,
                period=None,
                amplitude=1.0,
                phase_shift=0.0,
                vertical_shift=0.0):
    """Applies a custom seasonality function with transformations.

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param func: Seasonality function to apply.
    :type func: A callable object
    :param period: Optional period for the seasonal cycle.
    :type period: float or None
    :param amplitude: Multiplier to scale the seasonal pattern.
    :type amplitude: float
    :param phase_shift: Horizontal shift of the pattern.
    :type phase_shift: float
    :param vertical_shift: Vertical shift of the output.
    :type vertical_shift: float
    :return: Seasonally adjusted values.
    :rtype: numpy.ndarray
    """

    if period is not None:
        time_steps = (time_steps + phase_shift) % period
        return amplitude * func(time_steps) + vertical_shift
    return amplitude * func(time_steps + phase_shift) + vertical_shift


def noise(func,
          noise_level=1.0,
          n_points= 10,
          seed_n=666):
    """Generates random noise from a specified function.

    :param func: Function used to generate noise (e.g., np.random.normal).
    :type func: A callable object
    :param noise_level: Scaling factor for the noise.
    :type noise_level: float
    :param n_points: Number of data points to generate.
    :type n_points: int
    :param seed_n: Random seed for reproducibility.
    :type seed_n: int
    :return: Array of noise values.
    :rtype: numpy.ndarray
    """

    np.random.seed(seed_n)
    return noise_level * func(size=(n_points,))


def pattern(time_steps,
            pattern_func,
            trend_line,
            period,
            amplitude,
            x_shift,
            y_shift,
            noise_func=np.random.normal,
            noise_level=1.0,
            seed_n=666):
    """Combines trend, periodicity, noise, and vertical shift into a series of data points.

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param pattern_func: Periodic function to apply.
    :type pattern_func: A callable object
    :param trend_line: Slope of the trend component.
    :type trend_line: float
    :param period: Period of the periodic component.
    :type period: float
    :param amplitude: Amplitude of the periodic component.
    :type amplitude: float
    :param x_shift: Phase shift for the periodic function.
    :type x_shift: float
    :param y_shift: Constant vertical shift to apply.
    :type y_shift: float
    :param noise_func: Function to generate noise.
    :type noise_func: A callable object
    :param noise_level: Magnitude of the noise.
    :type noise_level: float
    :param seed_n: Seed for random number generator.
    :type seed_n: int
    :return: Final composed pattern as an array.
    :rtype: numpy.ndarray
    """

    return trend(time_steps, trend_line, 0) + \
           amplitude * periodicity(time_steps, pattern_func, x_shift, period) + \
           noise(noise_func, noise_level, time_steps.shape[0], seed_n) + \
           level(time_steps, y_shift)


def make_points(a=(0.0,),
                b=(1.0,),
                d_space=1,
                n_points=10,
                seed_n=666):
    """Generates random points within a given domain.

    :param a: Lower bounds for each dimension.
    :type a: tuple
    :param b: Upper bounds for each dimension.
    :type b: tuple
    :param d_space: Number of dimensions.
    :type d_space: int
    :param n_points: Number of points to generate.
    :type n_points: int
    :param seed_n: Random seed for reproducibility.
    :type seed_n: int
    :return: Array of shape (n_points, d_space) containing sampled points.
    :rtype: numpy.ndarray
    """

    np.random.seed(seed_n)
    ub = np.array([b] * n_points)
    lb = np.array([a] * n_points)
    rv = np.random.random(size=(n_points, d_space))
    return (ub - lb) * rv + lb


def weird_func_one(x):
    """Custom piecewise function combining cosine and exponential decay.

    :param x: Input array.
    :type x: numpy.ndarray
    :return: Evaluated function values.
    :rtype: numpy.ndarray
    """

    data = np.piecewise(x,
                        [x / 365 < 0.5, 0.5 <= x / 365],
                        [lambda y: np.cos(2 * np.pi * (y / 365)), lambda y: 1 / np.exp(3 * (y / 365))])
    return data


def weird_func_two(x):
    """Custom piecewise function combining constant, zero, and negative linear parts.

    :param x: Input array.
    :type x: numpy.ndarray
    :return: Evaluated function values.
    :rtype: numpy.ndarray
    """

    data = np.piecewise(x,
                        [x <= np.pi, np.pi < x, ((np.pi <= x) & (x <= 2 * np.pi))],
                        [1, 0, lambda y: -0.75 * y])
    return data


def seasonal_pattern(season_num):
    """Seasonal pattern using cosine and exponential decay based on input threshold.

    :param season_num: Normalized seasonal index.
    :type season_num: numpy.ndarray
    :return: Values representing the seasonal pattern.
    :rtype: numpy.ndarray
    """

    data = np.where(season_num < 0.5,
                    np.cos(2 * np.pi * season_num),
                    1 / np.exp(3 * season_num))
    return data


def seasonal_data(time_steps,
                  period=365.0,
                  amplitude=40.0,
                  phase=0.0):
    """Generates seasonal data using a given seasonal pattern.

    :param time_steps: Array of time steps.
    :type time_steps: numpy.ndarray
    :param period: Period of the seasonal pattern.
    :type period: float
    :param amplitude: Scaling factor for seasonal amplitude.
    :type amplitude: float
    :param phase: Horizontal phase shift.
    :type phase: float
    :return: Seasonal values based on input time steps.
    :rtype: numpy.ndarray
    """

    season_num = ((time_steps + phase) % period) / period
    data = amplitude * seasonal_pattern(season_num)
    return data
