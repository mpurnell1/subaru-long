# Disclaimers

Read these before installing any branch from this project.

- **This is experimental software.** It is not a product and comes with no warranty. You install
  and drive it at your own risk, and you are responsible for the car at all times.
- **AEB is off while openpilot longitudinal is on.** Automatic emergency braking and EyeSight's
  other collision features do not act while the alpha longitudinal toggle is enabled. Stay ready
  to brake.
- **The experimental AEB build is unproven.** `subaru-long-aeb` and `subaru-long-aeb-op` hand the
  brakes back to the camera when it calls for them. That has not been through a full automatic
  stop. Do not rely on it.
- **EyeSight can fault.** If the car dislikes a command, cruise and steering assist can switch off
  until you park, turn the car off, and open the driver's door for about ten seconds.
- **Untuned cars can accelerate and brake differently from what you expect.** Check the status
  table for your car.
- **Cars with no drives reported are untested on the road.** A first build may not hold speed, stop or pull
  away correctly.
- **Installing erases drives that have not uploaded.** Let anything you want to keep finish
  uploading in comma connect first.
- **A public route shows where you drove.** Anyone with its ID can see its location, speed and
  times.
