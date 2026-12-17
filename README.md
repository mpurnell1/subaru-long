# openpilot longitudinal for Subaru

Community branches that let openpilot control gas and brakes on Subarus, in two flavors:
stock openpilot and sunnypilot. Stock openpilot does not offer longitudinal on any Subaru
today. This is experimental software for people who are comfortable testing it.

## Status by car

| Car | Years | Status | sunnypilot | stock openpilot |
|---|---|---|---|---|
| Forester | 2019-21 | Tuned | `mpurnell1/subaru-long` | coming |
| Crosstrek, XV | 2020-23 | Tuned | `mpurnell1/subaru-long` | coming |
| Impreza | 2020-22 | Tuned on a Crosstrek, not yet driven on an Impreza | `mpurnell1/subaru-long` | coming |
| Impreza | 2017-19 | Works, untuned | `mpurnell1/subaru-long` | coming |
| Crosstrek, XV | 2018-19 | Works, untuned | `mpurnell1/subaru-long` | coming |
| Ascent | 2019-21 | Works, untuned | `mpurnell1/subaru-long` | coming |
| Outback | 2018-19 | In test, first drives | by invitation | not yet |
| Forester | 2022-24 | In test, first drives | by invitation | by invitation |
| Outback | 2015-17 | Not started, data wanted | | |
| Forester | 2017-18 | Not started, data wanted | | |
| Legacy | 2015-18 | Not started, data wanted | | |
| Outback, Legacy | 2020-22 | Blocked, needs extra hardware | | |
| Outback, Ascent | 2023 on | Blocked, needs extra hardware | | |
| Crosstrek, Impreza | 2024 on | Blocked, needs extra hardware | | |
| Crosstrek Hybrid, Forester Hybrid | 2020 | Not supported | | |

What the statuses mean:

- **Tuned**: gas and brake are fitted to this car from stock EyeSight driving data.
- **Works, untuned**: enabled on another car's numbers. Expect it to feel a little off.
- **In test**: a first build exists and is being driven by one or two owners. Ask before installing.
- **Not started, data wanted**: the car looks portable. A drive on stock EyeSight is the first step, see below.
- **Blocked**: on these cars the comma can listen to the camera's gas and brake commands but cannot
  replace them. Keeping the camera running would need a second device wired in at the camera.

Two ports are in test at a time. The next car is picked from the "data wanted" rows that have data.

## Before you install

- **AEB is off while openpilot longitudinal is on.** Automatic emergency braking, and EyeSight's
  other collision features, do not act while the alpha longitudinal toggle is enabled. Stay ready
  to brake.
- **EyeSight can fault.** If the car dislikes a command, cruise and steering assist may switch off
  until you park, turn the car off, and open the driver's door for about ten seconds.
- **Installing erases drives that have not uploaded.** Let anything you want to keep finish
  uploading in comma connect first.
- **You are the safety system.** This is not a product. Drive it the way you would supervise any
  alpha software.

## Installing

1. In the device's settings, uninstall the current software.
2. Choose custom software and enter the name from the table, for example `mpurnell1/subaru-long`.
3. After setup, while parked, turn on **alpha longitudinal** in the Developer settings. Without
   it the car drives exactly as it did before.

## Your first drive

Pick a quiet road where you can reach cruise speed. EyeSight will not set cruise in a parking lot.
Engage, follow a car to a complete stop if you can, and pull away again. Then share that drive,
however it went.

## Sharing a drive

Drives are how cars get supported and tuned. Two kinds are useful:

- **Stock EyeSight driving**: openpilot steering, the car's own cruise doing gas and brake. Highway
  with and without a car ahead, and stop-and-go traffic, are the most valuable.
- **Drives on one of these branches**, the first one above all.

How to share:

1. In [comma connect](https://connect.comma.ai), open the drive, go to Files, and upload all logs.
   The small logs that upload on their own do not contain what is needed.
2. Share it privately if you can. In comma connect you can share your device with one account,
   which shows your drives to that account only. The address to share with is given when you open
   a request.
3. If you prefer to make a single drive public, anyone with its ID can see its location and
   speed. Start and end the drive somewhere public, or share only a clip from the middle of it.

The sunnypilot forum's [Share a Route](https://community.sunnypilot.ai/t/share-a-route/1916) guide
walks through both options with screenshots.

Then open a [Share a drive](../../issues/new?template=drive.yml) issue. Shared drives are read for
the car's control data. They are not republished, and you can stop sharing once you hear back.

## Asking for your car

Open a [Request](../../issues/new?template=request.yml) issue. Check the table first: a blocked
car stays blocked until the hardware exists.

## How it works

The EyeSight camera tells the car how much throttle, engine speed and brake pressure it wants.
On the supported cars the comma sits between the camera and the car, so openpilot's commands are
sent in the camera's place, in the same format. The numbers that turn "accelerate this much" into
throttle and brake are measured per car from stock EyeSight driving.

## Credits

The global platform port started from [nathanakalish](https://github.com/nathanakalish)'s work.
Steering on the 2022-24 Forester is [jacobwaller](https://github.com/jacobwaller)'s angle steering
port. Stock driving data comes from owners and from comma's public
[commaCarSegments](https://huggingface.co/datasets/commaai/commaCarSegments) dataset.

The code on these branches is written with the help of an LLM and reviewed and driven by a human.
