# openpilot longitudinal for Subaru

Branches that let openpilot control gas and brake on Subarus. Stock openpilot does not offer
this on any Subaru today. It is experimental: read the [disclaimers](DISCLAIMERS.md) first.

## Your car

Each row names its branch. The name shown is the sunnypilot flavor; add `-op` for stock
openpilot (`mpurnell1/subaru-long-op`).

| Car | Years | Branch | Where it stands |
|---|---|---|---|
| Forester | 2019-21 | `mpurnell1/subaru-long` | Driven daily for months. Tuned on this car. |
| Crosstrek, XV | 2020-23 | `mpurnell1/subaru-long` | Tuned on a 2021 Crosstrek, where this port started. |
| Impreza | 2020-22 | `mpurnell1/subaru-long` | Same platform as the Crosstrek above. No drives reported yet. |
| Crosstrek, XV | 2018-19 | `mpurnell1/subaru-long` | Runs the 2020-23 Crosstrek's tune. No drives reported yet. |
| Impreza | 2017-19 | `mpurnell1/subaru-long` | Runs the 2020-23 Crosstrek's tune. No drives reported yet. |
| Ascent | 2019-21 | `mpurnell1/subaru-long` | Runs the 2020-23 Crosstrek's tune. No drives reported yet. |
| Outback | 2018-19 | `mpurnell1/subaru-preglobal-long` | In test on a 3.6R: it follows, brakes and stops. A fix for pulling away from a stop is waiting for its next drive. The 3.6 has its own tune; the 2.5 runs the Forester's. |
| Forester | 2022-24 | `mpurnell1/subaru-forester22-long` | Built, waiting for its first drive. Runs the 2019-21 Forester's tune. |
| Outback | 2015-17 | none yet | Same messages as the 2018-19 Outback. Needs a drive on stock EyeSight to start. |
| Forester | 2017-18 | none yet | Same family as the Outbacks above, no data yet. Needs a drive on stock EyeSight to start. |
| Legacy | 2015-18 | none yet | Same family as the Outbacks above, no data yet. Needs a drive on stock EyeSight to start. |

If your row says "no drives reported yet", yours would be the first. Please
[share it](SHARING.md), however it went.

Not possible today: Outback and Legacy 2020-22, Outback and Ascent 2023 and newer, Crosstrek and
Impreza 2024 and newer. On these the comma can read the camera's gas and brake commands but
cannot replace them; keeping the camera running would need a second device wired in at the
camera. The 2020 Crosstrek and Forester hybrids are not planned.

## AEB

Automatic emergency braking and EyeSight's other collision features do not act while openpilot
longitudinal is on. They work normally with the toggle off.

The 2019-21 Forester has a second branch that keeps the camera's AEB and hands it the brakes
when it calls for them: `mpurnell1/subaru-long-aeb` (`-op` for stock openpilot). On a 2021
Forester it gave the camera the brakes on five real activations, matching stock. A full stop
with no foot on the pedal has not been logged, and it has not been driven on any other car.

## Installing

1. On the device, uninstall the current software. This resets the device, so let your drives
   finish uploading first.
2. Choose custom software and enter `installer.comma.ai/` followed by the branch, for example
   `installer.comma.ai/mpurnell1/subaru-long`.
3. Start the car once so the device recognizes it, then turn the car off.
4. In the Developer settings, turn on **alpha longitudinal**. The toggle only appears after
   step 3. Without it the car drives exactly as it did before.

Later builds arrive through Settings, Software, check for updates.

## Your first drive

Pick a quiet road. Engage, follow a car to a complete stop if you can, and pull away again.
Then [share that drive](SHARING.md), however it went. Drives are how a car gets supported and
tuned.

## Asking for your car

Open a [Car request](../../issues/new?template=request.yml) issue. A stock EyeSight drive
from your car is the most useful thing you can attach.

## How it works

The EyeSight camera tells the car how much throttle, engine speed and brake pressure it wants.
On these cars the comma sits between the camera and the car, so openpilot's commands go in the
camera's place, in the same format. The numbers that turn "accelerate this much" into throttle
and brake are measured per car from stock EyeSight driving.

## Credits

The port started from [nathanakalish](https://github.com/nathanakalish)'s work. Steering on the
2022-24 Forester is [jacobwaller](https://github.com/jacobwaller)'s angle steering port. Stock
driving data comes from owners and from comma's public
[commaCarSegments](https://huggingface.co/datasets/commaai/commaCarSegments) dataset.

The code on these branches is written with the help of an LLM and reviewed and driven by humans.
