import sys
sys.path.insert(0, "/home/hatch/workspace/ipad-battery-monitor-nanmei/scripts")
import fetch_jamf
fetch_jamf.load_config("/home/hatch/workspace/ipad-battery-monitor-nanmei/config.json")
print("CART_LABELS:", fetch_jamf.CART_LABELS)
cases = [
    ("", "NMPS-A01", "A車", 1, "student"),
    ("", "NMPS-B15", "B車", 15, "student"),
    ("", "NMPS-C29", "C車", 29, "student"),
    ("", "NMPS-C30", "C車", 30, "student"),
    ("", "NMPS-T01", "老師機", 1, "teacher"),
    ("", "NMPS-T08", "老師機", 8, "teacher"),
    ("", "iPad 003", "D車", 3, "student"),
    ("", "iPad 011", "D車", 11, "student"),
    ("", "iPad 031", "E車", 1, "student"),
    ("", "iPad 038", "E車", 8, "student"),
    ("", "iPad 061", "F車", 1, "student"),
    ("", "iPad 121", "H車", 1, "student"),
    ("", "iPad 201", "J車", 21, "student"),
    ("", "iPad 301", "N車", 1, "student"),
    ("", "iPad 330", "N車", 30, "student"),
    ("", "iPad 090", "F車", 30, "student"),
    ("", "iPad 150", "H車", 30, "student"),
    ("", "iPad 180", "I車", 30, "student"),
    ("", "iPad 210", "J車", 30, "student"),
    ("", "iPad 240", "K車", 30, "student"),
    ("", "iPad 270", "L車", 30, "student"),
    ("", "iPad 300", "M車", 30, "student"),
    ("NMPS-C29", "iPad 029", "C車", 29, "student"),
    ("iPad 029", "NMPS-C29", "C車", 29, "student"),
    ("", "NMPS-A-01", "A車", 1, "student"),
    ("", "A01", "A車", 1, "student"),
    ("", "B01", "B車", 1, "student"),
    ("", "T01", "老師機", 1, "teacher"),
    ("", "未知平板", "其他", None, "other"),
    ("", "iPad 999", "其他", None, "other"),
]
failed = 0
for user, name, exp_label, exp_slot, exp_kind in cases:
    cart, label, kind, slot = fetch_jamf.classify(user, name)
    ok = (label == exp_label and slot == exp_slot and kind == exp_kind)
    print(("PASS" if ok else "FAIL"), f"user={user!r} name={name!r} -> {label} {slot}號 {kind} (預期 {exp_label} {exp_slot}號 {exp_kind})")
    if not ok:
        failed += 1
print(f"共 {len(cases)} 例，失敗 {failed} 例")
sys.exit(1 if failed else 0)
