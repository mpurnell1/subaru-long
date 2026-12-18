# openpilot longitudinal for Subaru

Community branches that let openpilot control gas and brakes on Subarus, in two flavors:
stock openpilot and sunnypilot. Stock openpilot does not offer longitudinal on any Subaru
today. This is experimental software for people who are comfortable testing it.

## Status by car

Every car is built in two flavors, sunnypilot and stock openpilot.

| | sunnypilot | stock openpilot |
|---|---|---|
| Ready cars | `mpurnell1/subaru-long` | `mpurnell1/subaru-long-op` |
| Outback 2018-19, in progress | `mpurnell1/subaru-preglobal-long` | `mpurnell1/subaru-preglobal-long-op` |
| Forester 2022-24, in progress | `mpurnell1/subaru-forester22-long` | `mpurnell1/subaru-forester22-long-op` |

All of these now carry the same code, so every car works on every branch of its flavor.

| Model | Years | Longitudinal | Tuned | AEB | Notes |
|---|---|---|:-:|---|---|
| Ascent | 2019-21 | Ready | ⬜ | Experimental | Own tune from stock drives |
| Ascent | 2023+ | Under investigation |  |  | The 2023 steers, with the car's own cruise |
| Crosstrek, XV | 2018-19 | Ready | ⬜ | Experimental | 2020-23 Crosstrek tune, no drives reported yet |
| Crosstrek, XV | 2020-23 | Ready | ✅ | Experimental |  |
| Crosstrek | 2024+ | Under investigation |  |  | 2024-25 steer, with the car's own cruise |
| Crosstrek Hybrid | 2020 | Not supported |  |  |  |
| Forester | 2017-18 | Ready | ⬜ | Off | 2019-21 Forester tune, no drives reported yet |
| Forester | 2019-21 | Ready | ✅ | Experimental |  |
| Forester | 2022-24 | In progress | ⬜ | Experimental | Own tune from a stock drive |
| Forester Hybrid | 2020 | Not supported |  |  |  |
| Impreza | 2017-19 | Ready | ⬜ | Experimental | Crosstrek tune, no drives reported yet |
| Impreza | 2020-22 | Ready | ✅ | Experimental | Crosstrek tune |
| Impreza | 2024+ | Under investigation |  |  | 2024-25 steer, with the car's own cruise |
| Legacy | 2015-18 | Ready | ⬜ | Off | 2019-21 Forester tune, no drives reported yet |
| Legacy | 2020-22 | Under investigation |  |  |  |
| Outback | 2015-17 | Ready | ⬜ | Off | 2019-21 Forester tune, no drives reported yet |
| Outback | 2018-19 | In progress | ⬜ | Off | 3.6 tuned; the 2.5 runs the 2019-21 Forester tune |
| Outback | 2020-22 | Under investigation |  |  |  |
| Outback | 2023+ | Under investigation |  |  | 2023-25 steer, with the car's own cruise |

Key:

- **Ready**: openpilot longitudinal works on this car.
- **In progress**: a first build exists for its first owners to drive.
- **Under investigation**: with the standard harness the comma can listen to the camera's gas and brake commands
  on these cars but cannot replace them. Replacing them means rewiring the harness, which gives up
  lateral control. Having both would require a hardware upgrade that has not yet been developed.
  A rewired harness is being tested first; a drive on stock EyeSight from one of these cars helps.
- **Not supported**: not yet supported by stock openpilot.

**Tuned** is checked when gas and brake are fitted to that car from stock EyeSight driving data.
Unchecked, the car runs on the tune named in the notes and can feel a little off.

AEB column, the most each car supports:

- **Off**: automatic emergency braking and EyeSight's other collision features do not act while
  openpilot longitudinal is on. They work normally with the toggle off.
- **Experimental**: the standard build has AEB off as above, and a second build keeps the camera's
  AEB and hands it the brakes when it calls for them: `mpurnell1/subaru-long-aeb` (sunnypilot) or
  `mpurnell1/subaru-long-aeb-op` (stock openpilot).
  On a 2021 Forester it gave the camera the brakes on five real activations, matching stock. A full
  stop with no foot on the pedal has not been logged. On the other cars marked experimental it is the
  same code, and their cameras raise the same collision alerts in comma's public drives (Impreza and
  Crosstrek 2017-19: nine, two of them full AEB stops; Crosstrek and Impreza 2020-23: seven; Ascent:
  six; Forester 2022-24: one), but no activation has been logged on this build. A 2020 Ascent has driven it.

## Good to know

- **Follow distance.** The follow-distance buttons on the steering wheel change openpilot's driving
  personality, which sets how closely it follows. On sunnypilot they move it closer or farther, as you
  would expect. On stock openpilot pressing either button cycles through the three options in a loop.
- **Hands-on-wheel beeps on the newer cars** (Forester 2022-24, Outback and Ascent 2023+, Crosstrek and
  Impreza 2024+). If the dash asks for your hands or beeps while openpilot is steering, that is the
  car's own lane centering timing out. Turn it off with the lane keep button on the steering wheel.

## Before you install

Read the [disclaimers](DISCLAIMERS.md). The short version: this is experimental, and AEB is off
while openpilot longitudinal is on.

## Installing

1. In the device's settings, uninstall the current software. This resets the device, so let your
   drives finish uploading first.
2. Choose custom software and enter the name from the table, for example `mpurnell1/subaru-long`.
3. Start the car once so the device recognizes it, then turn the car off.
4. In the Developer settings, turn on **alpha longitudinal**. The toggle only appears after step 3,
   and without it the car drives exactly as it did before.

## Your first drive

Pick a quiet road. Engage, follow a car to a complete stop if you can, and pull away again. Then share that drive,
however it went.

## Sharing a drive

Drives are how a car gets supported and tuned: stock EyeSight driving, and drives on these
branches. [How to share one](SHARING.md).

## Asking for your car

Open a [Car request](../../issues/new?template=request.yml) issue. Check the table first: a car under
investigation waits on the harness work described in the key.

A drive in dashcam mode still helps. The device records everything a port starts from, even on a
car it can't control yet.

## How it works

The EyeSight camera tells the car how much throttle, engine speed and brake pressure it wants.
On the supported cars the comma sits between the camera and the car, so openpilot's commands are
sent in the camera's place, in the same format. The numbers that turn "accelerate this much" into
throttle and brake are measured per car from stock EyeSight driving.

## Credits

The global platform port started from [nathanakalish](https://github.com/nathanakalish)'s work.
Steering on the 2022-24 Forester is [jacobwaller](https://github.com/jacobwaller)'s angle steering
port, from his work with [martinl](https://github.com/martinl). Platforms and steering work for the
newer cars come from [MostlyClueless94](https://github.com/MostlyClueless94)'s SubiPilot, and firmware
from [StarPilot](https://github.com/StarPilotHQ/StarPilot). Stock driving data comes from owners and from comma's public
[commaCarSegments](https://huggingface.co/datasets/commaai/commaCarSegments) dataset.

The code on these branches is written with the help of an LLM and reviewed and driven by humans
(including possibly you!).
