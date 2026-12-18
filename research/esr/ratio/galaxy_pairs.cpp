// Weighted data pairs. Coordinates, fiducial radial cells and weights are
// supplied by galaxy_windows.py. The command accepts only the binary stream
// that it writes locally.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

using Key = std::array<int, 3>;
using Stream = std::array<double, 7>;
using Vec = std::vector<double>;

struct Point {
  double x, y, z, redshift, weight, r, r2, f;
  int bin;
};

struct Counts {
  uint64_t count = 0;
  double w = 0, wz = 0, wz2 = 0, z = 0;
  Vec center, edge, difference;
  Counts(int n) : center(n), edge(n), difference(n + 1) {}
  void add(const Point &p, const Point &q, const Vec &r) {
    const double m = .5 * (p.redshift + q.redshift);
    const double weight = p.weight * q.weight;
    ++count;
    w += weight;
    wz += weight * m;
    wz2 += weight * m * m;
    z += m;
    center[static_cast<int>(.5 * (p.f + q.f))] += weight;
    const Point &lo = p.bin <= q.bin ? p : q;
    const Point &hi = p.bin <= q.bin ? q : p;
    const int a = lo.bin, b = hi.bin;
    if (a == b) {
      edge[a] += weight;
      return;
    }
    // Weight each intersected cell by its share of this pair's fiducial
    // radial path. Complete interior cells enter through a range update.
    const double factor = weight / (hi.r - lo.r);
    edge[a] += factor * (r[a + 1] - lo.r);
    edge[b] += factor * (hi.r - r[b]);
    if (a + 1 < b) {
      difference[a + 1] += factor;
      difference[b] -= factor;
    }
  }

  void dump(const Vec &r) const {
    std::cout << count << ' ' << w << ' ' << wz << ' ' << wz2 << ' ' << z;
    for (double v : center)
      std::cout << ' ' << v;
    double k = 0;
    for (size_t i = 0; i < edge.size(); ++i) {
      k += difference[i];
      std::cout << ' ' << edge[i] + k * (r[i + 1] - r[i]);
    }
    std::cout << '\n';
  }
};

template <class T> void receive(T *out, std::size_t n) {
  if (!std::cin.read(reinterpret_cast<char *>(out),
                     static_cast<std::streamsize>(sizeof(T) * n)))
    throw std::runtime_error("short input");
}

int main(int argc, char **argv) {
  if (argc != 3)
    return 2;
  const int N = std::stoi(argv[1]), n = std::stoi(argv[2]);
  if (n <= 0 || n > 20000 || N <= 0 || N > 5000000)
    return 2;
  Vec r(n + 1);
  receive(r.data(), r.size());
  if (!std::is_sorted(r.begin(), r.end()))
    return 2;
  constexpr double side = 150;
  std::map<Key, std::vector<Point>> cells;
  for (int i = 0; i < N; ++i) {
    Stream row;
    receive(row.data(), row.size());
    for (double a : row)
      if (!std::isfinite(a))
        return 2;
    const auto [x, y, z, red, w, d, f] = row;
    if (f < 0 || f >= n || w <= 0)
      return 2;
    int b = static_cast<int>(f);
    if (d < r[b] - 1e-7 || d > r[b + 1] + 1e-7)
      return 2;
    const Key key = {int(floor(x / side)), int(floor(y / side)),
                     int(floor(z / side))};
    cells[key].push_back({x, y, z, red, w, d, d * d, f, b});
  }
  if (std::cin.peek() != std::char_traits<char>::eof())
    return 2;
  std::vector<Counts> hist(25, Counts(n));
  for (const auto &[key, a] : cells) {
    for (int dx = 0; dx <= 1; ++dx)
      for (int dy = -1; dy <= 1; ++dy)
        for (int dz = -1; dz <= 1; ++dz) {
          const Key other = {key[0] + dx, key[1] + dy, key[2] + dz};
          if (other < key)
            continue;
          const auto it = cells.find(other);
          if (it == cells.end())
            continue;
          const auto &b = it->second;
          const bool same = key == other;
          for (size_t i = 0; i < a.size(); ++i) {
            const auto &p = a[i];
            const double x =
                std::clamp(p.x, side * other[0], side * (other[0] + 1)) - p.x;
            const double y =
                std::clamp(p.y, side * other[1], side * (other[1] + 1)) - p.y;
            const double z =
                std::clamp(p.z, side * other[2], side * (other[2] + 1)) - p.z;
            if (x * x + y * y + z * z >= 22500)
              continue;
            for (size_t j = same ? i + 1 : 0; j < b.size(); ++j) {
              const auto &q = b[j];
              const double u = p.x - q.x, v = p.y - q.y, h = p.z - q.z;
              const double ss = u * u + v * v + h * h;
              if (ss < 625 || ss >= 22500)
                continue;
              const int s = ss < 2500    ? 0
                            : ss < 6400  ? 1
                            : ss < 14400 ? 2
                            : ss < 16900 ? 3
                                         : 4;
              const double dr = p.r2 - q.r2;
              const double mu2 = dr * dr / (ss * (2 * (p.r2 + q.r2) - ss));
              const int m = mu2 < .04   ? 0
                            : mu2 < .16 ? 1
                            : mu2 < .36 ? 2
                            : mu2 < .64 ? 3
                                        : 4;
              hist[5 * s + m].add(p, q, r);
            }
          }
        }
  }
  std::cout << std::setprecision(17);
  for (auto &h : hist)
    h.dump(r);
}
