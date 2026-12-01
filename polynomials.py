class Polynomial:
  def __init__ (self, coefs):
      self.coefficients = coefs
  def degree(self):
      return len(self.coefficients)-1
  def __str__(self):
        coefs = self.coefficients
        terms = []

        if coefs[0]:
            terms.append(str(coefs[0]))
        if self.degree() > 0 and coefs[1]:
            terms.append(f"{'' if coefs[1] == 1 else coefs[1]}x")

        terms += [f"{'' if c == 1 else c}x^{d}"
              for d, c in enumerate(coefs[2:], start=2) if c]
        return " + ".join(reversed(terms)) or "0"

  def _trimmed(self):
    coefs = list(self.coefficients)
    while coefs and coefs[-1] == 0:
      coefs.pop()
    return tuple(coefs)

  def __add__(self, other):
    if isinstance(other, Polynomial):
      n = max(len(self.coefficients), len(other.coefficients))
      a = tuple(self.coefficients) + (0,) * (n - len(self.coefficients))
      b = tuple(other.coefficients) + (0,) * (n - len(other.coefficients))
      return Polynomial(x + y for x, y in zip(a, b))
    if isinstance(other, (int, float)):
      first = self.coefficients[0] + other
      return Polynomial((first,) + tuple(self.coefficients[1:]))
    return NotImplemented

  __radd__ = __add__

  def __eq__(self, other):
    if not isinstance(other, Polynomial):
      return NotImplemented
    return self._trimmed() == other._trimmed()
  

 
