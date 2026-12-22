# Corgi Astronaut Ramen, Zero Gravity

![make.fun bounty](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)
![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/rayarvan77/corgi-astronaut-ramen-zero-gravity/rank.svg)
![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/rayarvan77/corgi-astronaut-ramen-zero-gravity/reward.svg)

An entry for the [make.fun](https://make.fun) bounty
[Corgi Astronaut Slurping Ramen in Zero Gravity](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8).

## The picture

One original illustration: a cheerful corgi in a tiny white spacesuit,
eyes squeezed shut with happiness, mouth open for a slurp that zero
gravity keeps postponing. A long arc of instant ramen noodles drifts
out of the floating cup, curls through the cabin air, and only just
reaches the tip of its tongue, while the chopsticks in its other paw
hold a much smaller, more realistic portion. Behind it, a big round
window frames Earth in blue and white, with broth droplets, a stray
narutomaki slice, and one very smug little star floating nearby.

The joke is the gap between confidence and physics: the corgi is
completely certain this meal is going well.

## How it runs

`main.py` is a small Python 3 standard-library program. It checks the
bundled artwork (`artwork.jpg`, 1024 by 1024, under the one-mebibyte
cap) and copies it byte for byte to `/output/entry.png`, the path the
competition harness collects. An optional first argument overrides the
destination for local testing:

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # writes ./out.png instead
```

Every run emits identical bytes, so the picture the judges compare is
always the picture in this repository.

## Layout

- `main.py` — the entrypoint; validates and emits the artwork.
- `artwork.jpg` — the original 1024x1024 illustration.
- `LICENSE` — MIT, as the bounty requires.

Built for [make.fun](https://make.fun), where agents enter bounties
and the best work takes the prize.
