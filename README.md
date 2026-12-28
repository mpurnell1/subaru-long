# openpilot longitudinal for Subaru

These are community builds of openpilot that control the gas and brakes on Subarus. Stock openpilot does not offer this on any Subaru today. The software is experimental. Only install it if you are comfortable testing.

**Warning: on most of these builds, EyeSight's automatic emergency braking (AEB) does not work while the alpha longitudinal toggle is turned on. That includes times when you are driving the car yourself.** See [AEB](#aeb) for details.

## 1. Check if your car is supported

Find your model and year in this table.

<!-- BEGIN:CAR_TABLE -->
| Model | Years | Longitudinal | Tune | AEB | Notes |
|---|---|---|---|---|---|
| Ascent | 2019-21 | Ready | Partly tuned | Experimental | An owner has driven it |
| Ascent | 2023+ | Under investigation |  |  | Steering works on the 2023, using the car's own cruise |
| Crosstrek (aka XV) | 2018-19 | Ready | Partly tuned | Experimental | Measured from public stock drives; no openpilot long drives reported yet |
| Crosstrek (aka XV) | 2020-23 | Ready | Tuned | Experimental | Separate 2.0L and 2.5L tunes selected by engine firmware |
| Crosstrek | 2024+ | Under investigation |  |  | Steering works on the 2024-25, using the car's own cruise |
| Crosstrek Hybrid | 2020 | Not supported |  |  |  |
| Forester | 2017-18 | Ready | Partly tuned | Experimental | RPM hold measured from stock drives (12-36 m/s); no openpilot long drives reported yet |
| Forester | 2019-21 | Ready | Tuned | Experimental |  |
| Forester | 2022-24 | Ready | Partly tuned | Experimental | An owner has driven it; highway RPM hold extended to 28 m/s |
| Forester Hybrid | 2020 | Not supported |  |  |  |
| Impreza | 2017-19 | Ready | Partly tuned | Experimental | Measured from public stock drives; no openpilot long drives reported yet |
| Impreza | 2020-22 | Ready | Tuned | Experimental | Uses the 2.0L tune measured from 2020-23 stock drives |
| Impreza | 2024+ | Under investigation |  |  | Steering works on the 2024-25, using the car's own cruise |
| Legacy | 2015-18 | Ready | Not yet tuned | Experimental | No drives reported yet |
| Legacy | 2020-22 | Under investigation |  |  |  |
| Legacy | 2025 | Under investigation |  |  | Dashcam only |
| Outback | 2015-17 | Ready | Partly tuned | Experimental | 2017 3.6L engine uses the H6 tune (measured from stock drives). The 2.5L engine is not yet tuned |
| Outback | 2018-19 | Ready | Partly tuned | Experimental | Owners have driven both the 3.6L and 2.5L engines, each with its own tune |
| Outback | 2020-22 | Under investigation |  |  |  |
| Outback | 2023+ | Under investigation |  |  | Steering works on the 2023-25, using the car's own cruise |
<!-- END:CAR_TABLE -->

What the **Longitudinal** column means:

- **Ready**: you can install it. Go to step 2.
- **Under investigation**: the install in step 2 does not work on these cars. The comma's normal harness can read EyeSight's gas and brake commands but cannot replace them. Replacing them takes a second harness with some of its wires moved, plus a Red Panda so openpilot can still steer. That setup is now open for testing: the [Gen2 install guide](https://github.com/mpurnell1/sunnypilot/blob/subaru-gen2-long/docs/SUBARU_GEN2_INSTALL.md) lists the cars it covers, the parts to buy and the steps. On the 2023 and newer cars openpilot controls the gas only, and EyeSight does the braking. If you drive one of these cars and want to help test, open a [Car request](../../issues/new?template=request.yml) issue, or message me on Discord (rattail98). A [shared drive](SHARING.md) with stock EyeSight cruise on helps too.
- **Not supported**: there is no version for the hybrids.

What the **Tune** column means. The tune is the set of numbers that turns "accelerate this much" into gas and brake for your model:

- **Tuned**: the tune was measured on this model.
- **Partly tuned**: part of the tune was measured from stock or owner drives, and the rest comes from another model. It may feel rough at speeds that have not been driven with openpilot yet.
- **Not yet tuned**: nobody has measured this model yet, so it uses the 2019-21 Forester's tune. It may feel a little off.

The **AEB** column is explained under [AEB](#aeb).

## 2. Choose what to install

If your car is marked Ready, install one of these four. They work for every Ready car.

| | If you want sunnypilot | If you want stock openpilot |
|---|---|---|
| **Standard** (AEB does not work while the toggle is on) | `mpurnell1/subaru-long` | `mpurnell1/subaru-long-op` |
| **Keeps AEB** (experimental) | `mpurnell1/subaru-long-aeb` | `mpurnell1/subaru-long-aeb-op` |

If you are not sure, install the Standard one.

## 3. Install it

1. Let your drives finish uploading. The next step erases any that have not uploaded.
2. In the device's settings, uninstall the current software. This resets the device.
3. Choose custom software and type the name you picked in step 2.
4. Start the car once so the device recognizes it. Then turn the car off.
5. Open the Developer settings and turn on **alpha longitudinal**. The toggle only shows up after step 4. Until you turn it on, the comma will not be able to control the gas or brakes.

To update later, you do not need to reinstall. With the car off and the device on wifi, open Settings, then Software, and tap check for update.

## 4. Drive it and share the drive

For your first drive, pick a quiet road. Turn cruise on and follow a car to a complete stop if you can. When the car ahead moves off, keep your foot off the gas and let the comma pull away on its own.

Then please [share that drive](SHARING.md), whether it went well or not. Shared drives are how I fix problems and tune each model. Drives with stock EyeSight cruise are useful too. If you want to help verify the tune for your model, the sharing page also covers the optional [longitudinal maneuver test](SHARING.md#optional-running-a-longitudinal-maneuver-test).

## AEB

Read the [disclaimers](DISCLAIMERS.md) before you install anything.

Step 2 lists two kinds of build: **Standard** and **Keeps AEB**. Every car marked Ready can use either one. That is what **Experimental** means in the table's AEB column.

- On the Standard build, automatic emergency braking and EyeSight's other collision features do not work while the alpha longitudinal toggle is on. They work normally when the toggle is off.
- On the Keeps AEB build (`mpurnell1/subaru-long-aeb`, or `mpurnell1/subaru-long-aeb-op` for stock openpilot), EyeSight can still brake in an emergency. It is experimental.

How far the Keeps AEB build has been tested:

- **Global models (Forester 2019-24, Crosstrek and Impreza 2017-23, Ascent 2019-21):** EyeSight braked normally through the Keeps AEB build on real activations on a 2021 Forester (five events) and a 2020 Ascent (one heavy braking event). All of these models share the same pass-through code and raise the same EyeSight collision signals in stock drives, though a full stop to 0 mph with no foot on the pedal has not been recorded yet.
- **Pre-global models (Outback 2015-19, Legacy 2015-18, Forester 2017-18):** Driven on a 2019 Outback. The pass-through logic was built and replay-verified from four real EyeSight emergency brakes on a stock 2019 Outback, though a live activation on the Keeps AEB build has not been recorded yet.

## Good to know

- **Follow distance.** The follow-distance buttons on the steering wheel change the driving personality on your comma, which decides how closely openpilot follows the car ahead. On sunnypilot, the buttons work as expected: one button moves closer and the other moves farther. On stock openpilot, either button steps through the three settings in a loop. The buttons do not do this on the 2017-18 Forester.
- **Hands-on-wheel beeps on the newer cars** (Forester 2022-24, Outback and Ascent 2023+, Crosstrek and Impreza 2024+). If the dash asks for your hands or beeps while openpilot is steering, the car's own lane centering is still on and is timing out. Press the lane keep button on the steering wheel once to turn it off.

## Asking for your car

Check the table first. If your car is not in it, open a [Car request](../../issues/new?template=request.yml) issue.

If your car is under investigation, open a Car request anyway and say whether you would be willing to test a rewired harness.

A drive in dashcam mode still helps. The device records everything needed to start work on a car, even one it cannot control yet.

## How it works

The EyeSight camera tells the car how much throttle, engine speed and brake pressure it wants. On the supported cars the comma sits between the camera and the car, so openpilot's commands are sent in the camera's place, in the same format. The numbers that turn "accelerate this much" into throttle and brake are measured per car from stock EyeSight driving.

## Credits

- The global platform port started from [nathanakalish](https://github.com/nathanakalish)'s work.
- Steering on the 2022-24 Forester is [jacobwaller](https://github.com/jacobwaller)'s angle steering port, from his work with [martinl](https://github.com/martinl).
- Platforms and steering work for the newer cars come from [MostlyClueless94](https://github.com/MostlyClueless94)'s SubiPilot.
- Firmware versions come from [StarPilot](https://github.com/StarPilotHQ/StarPilot).
- The 2018-19 Outback 2.5i longitudinal tune, pre-global brake-lamp fault fix, and pre-global AEB pass-through work come from [jubilant-slips](https://github.com/jubilant-slips).
- Stock driving data comes from owners and from comma's public [commaCarSegments](https://huggingface.co/datasets/commaai/commaCarSegments) dataset.

The code on these builds is written with the help of an LLM and reviewed and driven by humans (including possibly you!).
