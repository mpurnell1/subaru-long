# Sharing a drive

Drives are how a car gets supported and tuned. Two kinds help:

- **Stock EyeSight driving**: openpilot steering, the car's own cruise doing gas and brake. Highway
  with and without a car ahead, stop-and-go traffic, and hills are the most useful.
- **A drive on one of these branches**, the first one above all.

## 1. Upload all the logs

1. Open [comma connect](https://connect.comma.ai) and select the drive.
2. Open **Files**. Under **All logs**, click **upload logs**.
3. Open **View upload queue** and wait until it is empty.

The small logs that upload on their own do not contain the car's control data.

## 2. Keep the drive

Open **More info** and turn **Preserved** on, so the drive is not deleted.

## 3. Share it

**Privately** (preferred). Click the gear icon on your device, enter `EMAIL TO BE ADDED` under
share by email, and confirm. Only that account can see your drives. It can see all drives on
the device, not just this one.

**Publicly.** Open **More info** on the drive and turn **Public access** on. Only this drive is
visible, but to anyone who has its ID, with its location, speed and times. Start and end somewhere
public if you use this.

## 4. Send the route ID

Open **More info**, copy the **Route ID**, and put it in a
[Share a drive](../../issues/new?template=drive.yml) issue.

The sunnypilot forum's [Share a Route](https://community.sunnypilot.ai/t/share-a-route/1916) guide
shows each of these steps with screenshots.

Shared drives are read for the car's control data and are not republished.
