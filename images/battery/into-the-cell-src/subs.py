import json
S=[(0.4,2.9,"Tonight's field trip: inside an electric car's battery."),
(3.0,4.9,"Shrink mode on. Hold on tight!"),
(5.0,6.9,"Now we're about a million times smaller. Next stop: under the car."),
(7.3,9.8,"The battery pack lies flat under the floor, and right now it's fast charging."),
(9.9,12.3,"First, a visit to the BMS: the Battery Management System."),
(12.8,15.6,"The BMS reads every cell's voltage, the current and the temperature."),
(15.7,18.7,"It estimates SOC, the State of Charge, and SOH, the State of Health."),
(19.2,21.8,"Welcome to the pack: modules wired in series, about 400 volts."),
(21.9,24.3,"Orange means high voltage. Let's drop into a module."),
(24.8,27.4,"A module is a group of cells joined by copper busbars."),
(27.5,29.8,"Let's dive into one cell!"),
(30.4,33.4,"We're inside a lithium-ion cell, floating in electrolyte."),
(33.5,36.4,"Graphite anode on the left, NMC cathode on the right, a separator in between."),
(36.5,39.7,"While charging, lithium ions swim from the cathode to the anode."),
(40.3,42.6,"Uh oh. We're charging too fast, so lithium is plating on the anode."),
(42.7,44.4,"Reversing for a closer look... beep, beep..."),
(44.5,46.8,"Ouch! A lithium dendrite just poked us in the rear!"),
(47.1,49.9,"Escape! Back out through the cell, module, pack and car!"),
(50.3,53.4,"Back to full size, with one small bandage."),
(53.6,57.0,"Dendrites can pierce the separator and short the cell. That's why the BMS limits charging current.")]
def ts(t,sep):
    ms=int(round(t*1000));h,ms=divmod(ms,3600000);m,ms=divmod(ms,60000);s,ms=divmod(ms,1000);return f"{h:02}:{m:02}:{s:02}{sep}{ms:03}"
open('into-the-cell.en.srt','w').write("\n".join(f"{i+1}\n{ts(a,',')} --> {ts(b,',')}\n{t}\n" for i,(a,b,t) in enumerate(S)))
open('into-the-cell.en.vtt','w').write("WEBVTT\n\n"+"\n".join(f"{ts(a,'.')} --> {ts(b,'.')}\n{t}\n" for a,b,t in S))
json.dump(S,open('subs.json','w'))
