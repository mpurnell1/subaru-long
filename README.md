# openpilot longitudinal for Subaru

Community builds that let openpilot control gas and brakes on Subarus. Stock openpilot does not
offer longitudinal on any Subaru today. This is experimental software for people who are
comfortable testing it.

**On most of these builds, EyeSight's automatic emergency braking is off whenever the alpha
longitudinal toggle is on, even while you are driving the car yourself.** See [AEB](#aeb).

## 1. Find your car

| Model | Years | Longitudinal | Tune | AEB | Notes |
|---|---|---|---|---|---|
| Ascent | 2019-21 | Ready | Partly | Experimental | Driven by an owner |
| Ascent | 2023+ | Under investigation |  |  | The 2023 steers, with the car's own cruise |
| Crosstrek, XV | 2018-19 | Ready | Borrowed | Experimental | No drives reported yet |
| Crosstrek, XV | 2020-23 | Ready | Own | Experimental |  |
| Crosstrek | 2024+ | Under investigation |  |  | 2024-25 steer, with the car's own cruise |
| Crosstrek Hybrid | 2020 | Not supported |  |  |  |
| Forester | 2017-18 | Ready | Borrowed | Off | No drives reported yet |
| Forester | 2019-21 | Ready | Own | Experimental |  |
| Forester | 2022-24 | Ready | Partly | Experimental | Driven by an owner |
| Forester Hybrid | 2020 | Not supported |  |  |  |
| Impreza | 2017-19 | Ready | Borrowed | Experimental | No drives reported yet |
| Impreza | 2020-22 | Ready | Own | Experimental | Shares the 2020-23 Crosstrek's tune |
| Impreza | 2024+ | Under investigation |  |  | 2024-25 steer, with the car's own cruise |
| Legacy | 2015-18 | Ready | Borrowed | Off | No drives reported yet |
| Legacy | 2020-22 | Under investigation |  |  |  |
| Outback | 2015-17 | Ready | Borrowed | Off | No drives reported yet |
| Outback | 2018-19 | Ready | Partly | Off | The 3.6 is driven by an owner and has its own tune; the 2.5 is borrowed |
| Outback | 2020-22 | Under investigation |  |  |  |
| Outback | 2023+ | Under investigation |  |  | 2023-25 steer, with the car's own cruise |

**Longitudinal**

- **Ready**: openpilot longitudinal works on this car. Go to step 2.
- **Under investigation**: with the standard harness the comma can listen to the camera's gas and
  brake commands on these cars but cannot replace them. Replacing them means rewiring the harness,
  which gives up openpilot's steering. Having both needs hardware that has not been developed yet.
  A rewired harness is being tested first. There is nothing to install yet, but a drive on stock
  EyeSight from one of these cars helps.
- **Not supported**: there is no longitudinal port for the hybrids.

**Tune**, how well gas and brake are fitted to the car:

- **Own**: fitted to this car from stock EyeSight driving.
- **Partly**: some of it is fitted from one owner's drives and the rest is borrowed. Expect rough
  edges at speeds that owner has not driven.
- **Borrowed**: runs the nearest car's tune (the 2019-21 Forester's on the 2015-18 cars, the
  2020-23 Crosstrek's on the 2017-19 Impreza and 2018-19 Crosstrek). It can feel a little off.

## 2. Pick your build

Every car marked Ready installs the same build. Two choices change its name: sunnypilot or stock
openpilot, and whether to try the build that keeps AEB.

| | sunnypilot | stock openpilot |
|---|---|---|
| Standard, AEB off | `mpurnell1/subaru-long` | `mpurnell1/subaru-long-op` |
| Keeps AEB, experimental, for cars whose AEB column says Experimental | `mpurnell1/subaru-long-aeb` | `mpurnell1/subaru-long-aeb-op` |

Already on a build named for one car (`subaru-preglobal-long`, `subaru-forester22-long`, or either
with `-op`)? It is the same software as the standard build and keeps getting the same updates, so
there is no need to switch.

## 3. Install

1. In the device's settings, uninstall the current software. This resets the device, so let your
   drives finish uploading first.
2. Choose custom software and enter the name from step 2.
3. Start the car once so the device recognizes it, then turn the car off.
4. In the Developer settings, turn on **alpha longitudinal**. The toggle only appears after step 3,
   and without it the car drives exactly as it did before.

To update later: with the car off and the device on wifi, open Settings, Software, and check for
update. No reinstall is needed.

## 4. Drive it, then share the drive

Pick a quiet road. Engage, follow a car to a complete stop if you can, and pull away again. Then
share that drive, however it went.

Drives are how a car gets supported and tuned: stock EyeSight driving, and drives on these
builds. [How to share one](SHARING.md).

This is one person working in the evenings. Expect a shared drive to be read within a few days.

## AEB

Read the [disclaimers](DISCLAIMERS.md) before installing.

The AEB column in the table is the most each car supports:

- **Off**: automatic emergency braking and EyeSight's other collision features do not act while
  the alpha longitudinal toggle is on. They work normally with the toggle off.
- **Experimental**: the standard build has AEB off as above. A second build,
  `mpurnell1/subaru-long-aeb`, keeps the camera's AEB and hands it the brakes when it calls for
  them.
  On a 2021 Forester it gave the camera the brakes on five real activations, matching stock. A full
  stop with no foot on the pedal has not been logged. On the other cars marked Experimental it is the
  same code, and their cameras raise the same collision alerts in comma's public drives (Impreza and
  Crosstrek 2017-19: nine, two of them full AEB stops; Crosstrek and Impreza 2020-23: seven; Ascent:
  six; Forester 2022-24: one), but no activation has been logged on this build. A 2020 Ascent has
  driven it.

## Good to know

- **Follow distance.** The follow-distance buttons on the steering wheel change openpilot's driving
  personality, which sets how closely it follows. On sunnypilot they move it closer or farther, as you
  would expect. On stock openpilot pressing either button cycles through the three options in a loop.
  The 2017-18 Forester's buttons do not do this.
- **Hands-on-wheel beeps on the newer cars** (Forester 2022-24, Outback and Ascent 2023+, Crosstrek and
  Impreza 2024+). If the dash asks for your hands or beeps while openpilot is steering, that is the
  car's own lane centering timing out. Turn it off with the lane keep button on the steering wheel.

## Asking for your car

Open a [Car request](../../issues/new?template=request.yml) issue. Check the table first: a car under
investigation waits on the harness work described under the table.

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

The code on these builds is written with the help of an LLM and reviewed and driven by humans
(including possibly you!).
