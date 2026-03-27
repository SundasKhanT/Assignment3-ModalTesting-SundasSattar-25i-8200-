
import csv
import os

OUTPUT_DIR = r"C:\Users\Sundas sattar\Desktop\Assignment3-ModalTesting(SundasSattar 25i-8200)"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ─────────────────────────────────────────────
# BVA 3-point around a boundary
# ─────────────────────────────────────────────
def bva3(boundary, step=1):
    """Return (below, at, above) for a boundary value."""
    return boundary - step, boundary, boundary + step


# ─────────────────────────────────────────────
# 1. USER (abstract base) – non-numeric fields
# ─────────────────────────────────────────────
user_data = [
    # Class,          Field,   Case,              Value,                           EP/BVA,  Valid/Invalid
    ["User", "name",  "Valid - typical",         "Alice Johnson",                 "EP: non-empty string",  "Valid"],
    ["User", "name",  "Valid - single char",      "A",                             "BVA: min length",       "Valid"],
    ["User", "name",  "Valid - max typical",      "A" * 50,                        "BVA: long name",        "Valid"],
    ["User", "name",  "Invalid - empty",          "",                              "EP: empty string",      "Invalid"],
    ["User", "name",  "Invalid - null",           "NULL",                          "EP: null value",        "Invalid"],
    ["User", "name",  "Invalid - numbers only",   "12345",                         "EP: non-alpha",         "Invalid"],
    ["User", "name",  "Invalid - special chars",  "@#$%^",                         "EP: special chars",     "Invalid"],

    ["User", "email", "Valid - standard",         "alice@example.com",             "EP: valid format",      "Valid"],
    ["User", "email", "Valid - subdomain",        "alice@mail.example.co.uk",      "EP: subdomain",         "Valid"],
    ["User", "email", "Invalid - no @",           "aliceexample.com",              "EP: missing @",         "Invalid"],
    ["User", "email", "Invalid - no domain",      "alice@",                        "EP: missing domain",    "Invalid"],
    ["User", "email", "Invalid - empty",          "",                              "EP: empty",             "Invalid"],
    ["User", "email", "Invalid - spaces",         "alice @example.com",            "EP: whitespace",        "Invalid"],

    ["User", "phone", "Valid - local format",     "0501234567",                    "EP: 10-digit",          "Valid"],
    ["User", "phone", "Valid - intl format",      "+966501234567",                 "EP: intl prefix",       "Valid"],
    ["User", "phone", "Invalid - too short",      "050123",                        "BVA: below min digits", "Invalid"],
    ["User", "phone", "Invalid - letters",        "05012ABCDE",                    "EP: non-numeric",       "Invalid"],
    ["User", "phone", "Invalid - empty",          "",                              "EP: empty",             "Invalid"],
    ["User", "phone", "Invalid - special chars",  "+966-abc-xyz",                  "EP: mixed invalid",     "Invalid"],
]

# ─────────────────────────────────────────────
# 2. GUEST PROFILE
# ─────────────────────────────────────────────
guest_data = [
    ["GuestProfile", "username", "Valid - typical",           "alice99",               "EP: alphanumeric",      "Valid"],
    ["GuestProfile", "username", "Valid - min length (3)",    "ali",                   "BVA: at min",           "Valid"],
    ["GuestProfile", "username", "Valid - just above min",    "alic",                  "BVA: above min",        "Valid"],
    ["GuestProfile", "username", "Invalid - below min (2)",   "al",                    "BVA: below min",        "Invalid"],
    ["GuestProfile", "username", "Valid - max length (20)",   "a" * 20,                "BVA: at max",           "Valid"],
    ["GuestProfile", "username", "Invalid - above max (21)",  "a" * 21,                "BVA: above max",        "Invalid"],
    ["GuestProfile", "username", "Invalid - empty",           "",                      "EP: empty",             "Invalid"],
    ["GuestProfile", "username", "Invalid - spaces",          "alice johnson",         "EP: whitespace",        "Invalid"],

    ["GuestProfile", "password", "Valid - strong",            "P@ssw0rd!",             "EP: mixed chars",       "Valid"],
    ["GuestProfile", "password", "Valid - min 8 chars",       "Abcd1234",              "BVA: at min",           "Valid"],
    ["GuestProfile", "password", "Valid - above min (9)",     "Abcd12345",             "BVA: above min",        "Valid"],
    ["GuestProfile", "password", "Invalid - below min (7)",   "Abcd123",               "BVA: below min",        "Invalid"],
    ["GuestProfile", "password", "Invalid - empty",           "",                      "EP: empty",             "Invalid"],
    ["GuestProfile", "password", "Invalid - no uppercase",    "password1",             "EP: no uppercase",      "Invalid"],
    ["GuestProfile", "password", "Invalid - spaces only",     "        ",              "EP: blank",             "Invalid"],

    ["GuestProfile", "loyaltyStatus", "Valid - true",         "True",                  "EP: boolean true",      "Valid"],
    ["GuestProfile", "loyaltyStatus", "Valid - false",        "False",                 "EP: boolean false",     "Valid"],
    ["GuestProfile", "loyaltyStatus", "Invalid - string",     "yes",                   "EP: non-boolean",       "Invalid"],
    ["GuestProfile", "loyaltyStatus", "Invalid - integer",    "1",                     "EP: integer not bool",  "Invalid"],
    ["GuestProfile", "loyaltyStatus", "Invalid - empty",      "",                      "EP: empty",             "Invalid"],
]

# ─────────────────────────────────────────────
# 3. ROOM – numeric: roomId, price; non-numeric: roomType, availability
# ─────────────────────────────────────────────
# BVA for roomId: min=1
bva_roomid_below, bva_roomid_at, bva_roomid_above = bva3(1)
# BVA for price: min=0 (exclusive, must be >0)
bva_price_low_below, bva_price_low_at, bva_price_low_above = bva3(0, step=0.01)
bva_price_high_below, bva_price_high_at, bva_price_high_above = bva3(10000, step=0.01)

room_data = [
    # roomId
    ["Room", "roomId", f"BVA - below min ({bva_roomid_below})",  str(bva_roomid_below),  "BVA: below min",   "Invalid"],
    ["Room", "roomId", f"BVA - at min ({bva_roomid_at})",        str(bva_roomid_at),     "BVA: at min",      "Valid"],
    ["Room", "roomId", f"BVA - above min ({bva_roomid_above})",  str(bva_roomid_above),  "BVA: above min",   "Valid"],
    ["Room", "roomId", "EP - typical valid",                      "150",                  "EP: mid range",    "Valid"],
    ["Room", "roomId", "EP - zero",                               "0",                    "EP: zero",         "Invalid"],
    ["Room", "roomId", "EP - negative",                           "-5",                   "EP: negative",     "Invalid"],
    ["Room", "roomId", "EP - float",                              "1.5",                  "EP: non-integer",  "Invalid"],
    ["Room", "roomId", "EP - string",                             "ABC",                  "EP: non-numeric",  "Invalid"],

    # price
    ["Room", "price", f"BVA - below min ({bva_price_low_below})", str(bva_price_low_below),  "BVA: below min",  "Invalid"],
    ["Room", "price", f"BVA - at min ({bva_price_low_at})",       str(bva_price_low_at),     "BVA: at min=0",   "Invalid"], 
    ["Room", "price", f"BVA - just above min ({bva_price_low_above})", str(bva_price_low_above), "BVA: above min", "Valid"],
    ["Room", "price", "EP - typical valid (500.00)",               "500.00",               "EP: mid range",    "Valid"],
    ["Room", "price", f"BVA - just below max ({bva_price_high_below})", str(round(bva_price_high_below,2)), "BVA: below max", "Valid"],
    ["Room", "price", f"BVA - at max ({bva_price_high_at})",       str(bva_price_high_at), "BVA: at max",     "Valid"],
    ["Room", "price", f"BVA - above max ({bva_price_high_above})", str(round(bva_price_high_above,2)), "BVA: above max", "Invalid"],
    ["Room", "price", "EP - negative",                             "-100.0",               "EP: negative",     "Invalid"],
    ["Room", "price", "EP - string",                               "free",                 "EP: non-numeric",  "Invalid"],

    # roomType (non-numeric)
    ["Room", "roomType", "Valid - Studio",       "Studio",            "EP: valid type",      "Valid"],
    ["Room", "roomType", "Valid - 1BR",          "1 Bedroom",         "EP: valid type",      "Valid"],
    ["Room", "roomType", "Valid - 2BR",          "2 Bedroom",         "EP: valid type",      "Valid"],
    ["Room", "roomType", "Valid - Penthouse",    "Penthouse",         "EP: valid type",      "Valid"],
    ["Room", "roomType", "Invalid - empty",      "",                  "EP: empty",           "Invalid"],
    ["Room", "roomType", "Invalid - numeric",    "123",               "EP: numeric as type", "Invalid"],
    ["Room", "roomType", "Invalid - unknown",    "Warehouse",         "EP: unknown type",    "Invalid"],

    # availability (Boolean)
    ["Room", "availability", "Valid - True",     "True",              "EP: boolean",         "Valid"],
    ["Room", "availability", "Valid - False",    "False",             "EP: boolean",         "Valid"],
    ["Room", "availability", "Invalid - string", "available",         "EP: non-boolean",     "Invalid"],
    ["Room", "availability", "Invalid - empty",  "",                  "EP: empty",           "Invalid"],
]

# ─────────────────────────────────────────────
# 4. BOOKING – numeric: bookingId, guestCount; non-numeric: dates, status
# ─────────────────────────────────────────────
bva_bid_below, bva_bid_at, bva_bid_above = bva3(1)
bva_gc_below, bva_gc_at, bva_gc_above = bva3(1)      
bva_gc_maxbelow, bva_gc_maxat, bva_gc_maxabove = bva3(10) 

booking_data = [
    # bookingId
    ["Booking", "bookingId", f"BVA - below min ({bva_bid_below})", str(bva_bid_below), "BVA: below min", "Invalid"],
    ["Booking", "bookingId", f"BVA - at min ({bva_bid_at})",       str(bva_bid_at),    "BVA: at min",    "Valid"],
    ["Booking", "bookingId", f"BVA - above min ({bva_bid_above})", str(bva_bid_above), "BVA: above min", "Valid"],
    ["Booking", "bookingId", "EP - typical",                        "1001",             "EP: mid range",  "Valid"],
    ["Booking", "bookingId", "EP - zero",                           "0",                "EP: zero",       "Invalid"],
    ["Booking", "bookingId", "EP - negative",                       "-1",               "EP: negative",   "Invalid"],
    ["Booking", "bookingId", "EP - string",                         "B#001",            "EP: non-int",    "Invalid"],

    # guestCount
    ["Booking", "guestCount", f"BVA - below min ({bva_gc_below})",     str(bva_gc_below),    "BVA: below min", "Invalid"],
    ["Booking", "guestCount", f"BVA - at min ({bva_gc_at})",           str(bva_gc_at),       "BVA: at min",    "Valid"],
    ["Booking", "guestCount", f"BVA - above min ({bva_gc_above})",     str(bva_gc_above),    "BVA: above min", "Valid"],
    ["Booking", "guestCount", "EP - typical (5)",                       "5",                  "EP: mid range",  "Valid"],
    ["Booking", "guestCount", f"BVA - below max ({bva_gc_maxbelow})",  str(bva_gc_maxbelow), "BVA: below max", "Valid"],
    ["Booking", "guestCount", f"BVA - at max ({bva_gc_maxat})",        str(bva_gc_maxat),    "BVA: at max",    "Valid"],
    ["Booking", "guestCount", f"BVA - above max ({bva_gc_maxabove})",  str(bva_gc_maxabove), "BVA: above max", "Invalid"],
    ["Booking", "guestCount", "EP - zero",                              "0",                  "EP: zero",       "Invalid"],
    ["Booking", "guestCount", "EP - float",                             "2.5",                "EP: non-int",    "Invalid"],
    ["Booking", "guestCount", "EP - negative",                          "-3",                 "EP: negative",   "Invalid"],
    ["Booking", "guestCount", "EP - string",                            "two",                "EP: non-numeric","Invalid"],

    # dates (DateRange - non-numeric)
    ["Booking", "dates", "Valid - future range",          "2025-06-01 to 2025-06-07",  "EP: valid future dates",       "Valid"],
    ["Booking", "dates", "Valid - same-day check-out",    "2025-06-01 to 2025-06-02",  "EP: 1-night minimum",         "Valid"],
    ["Booking", "dates", "Invalid - past dates",          "2020-01-01 to 2020-01-07",  "EP: past date range",         "Invalid"],
    ["Booking", "dates", "Invalid - checkout before checkin", "2025-06-07 to 2025-06-01", "EP: reversed range",       "Invalid"],
    ["Booking", "dates", "Invalid - same day in=out",     "2025-06-01 to 2025-06-01",  "BVA: zero-night stay",        "Invalid"],
    ["Booking", "dates", "Invalid - wrong format",        "01/06/2025 - 07/06/2025",   "EP: wrong format",            "Invalid"],
    ["Booking", "dates", "Invalid - empty",               "",                           "EP: empty",                   "Invalid"],

    # status (non-numeric)
    ["Booking", "status", "Valid - Pending",    "Pending",    "EP: valid status",   "Valid"],
    ["Booking", "status", "Valid - Confirmed",  "Confirmed",  "EP: valid status",   "Valid"],
    ["Booking", "status", "Valid - Cancelled",  "Cancelled",  "EP: valid status",   "Valid"],
    ["Booking", "status", "Valid - Completed",  "Completed",  "EP: valid status",   "Valid"],
    ["Booking", "status", "Invalid - unknown",  "Waiting",    "EP: unknown status", "Invalid"],
    ["Booking", "status", "Invalid - empty",    "",           "EP: empty",          "Invalid"],
    ["Booking", "status", "Invalid - numeric",  "1",          "EP: numeric",        "Invalid"],
]

# ─────────────────────────────────────────────
# 5. PAYMENT – numeric: paymentId, amount; non-numeric: method, isDiscounted
# ─────────────────────────────────────────────
bva_pid_below, bva_pid_at, bva_pid_above = bva3(1)
bva_amt_low_b, bva_amt_low_a, bva_amt_low_ab = bva3(0, step=0.01)
bva_amt_high_b, bva_amt_high_a, bva_amt_high_ab = bva3(50000, step=0.01)

payment_data = [
    # paymentId
    ["Payment", "paymentId", f"BVA - below min ({bva_pid_below})", str(bva_pid_below), "BVA: below min", "Invalid"],
    ["Payment", "paymentId", f"BVA - at min ({bva_pid_at})",       str(bva_pid_at),    "BVA: at min",    "Valid"],
    ["Payment", "paymentId", f"BVA - above min ({bva_pid_above})", str(bva_pid_above), "BVA: above min", "Valid"],
    ["Payment", "paymentId", "EP - typical",                        "5001",             "EP: mid range",  "Valid"],
    ["Payment", "paymentId", "EP - zero",                           "0",                "EP: zero",       "Invalid"],
    ["Payment", "paymentId", "EP - negative",                       "-1",               "EP: negative",   "Invalid"],
    ["Payment", "paymentId", "EP - non-integer",                    "P-001",            "EP: non-numeric","Invalid"],

    # amount
    ["Payment", "amount", f"BVA - below min ({bva_amt_low_b})",    str(round(bva_amt_low_b,2)),  "BVA: below min",  "Invalid"],
    ["Payment", "amount", f"BVA - at min ({bva_amt_low_a})",       str(bva_amt_low_a),            "BVA: at zero",    "Invalid"],
    ["Payment", "amount", f"BVA - just above min ({bva_amt_low_ab})", str(round(bva_amt_low_ab,2)), "BVA: above min", "Valid"],
    ["Payment", "amount", "EP - typical (1500.00)",                 "1500.00",                    "EP: mid range",   "Valid"],
    ["Payment", "amount", "EP - with 10% discount (e.g. 1350.00)", "1350.00",                    "EP: discounted",  "Valid"],
    ["Payment", "amount", f"BVA - below max ({round(bva_amt_high_b,2)})", str(round(bva_amt_high_b,2)), "BVA: below max", "Valid"],
    ["Payment", "amount", f"BVA - at max ({bva_amt_high_a})",      str(bva_amt_high_a),           "BVA: at max",     "Valid"],
    ["Payment", "amount", f"BVA - above max ({round(bva_amt_high_ab,2)})", str(round(bva_amt_high_ab,2)), "BVA: above max","Invalid"],
    ["Payment", "amount", "EP - negative",                          "-200.00",                    "EP: negative",    "Invalid"],
    ["Payment", "amount", "EP - string",                            "free",                       "EP: non-numeric", "Invalid"],

    # method (non-numeric)
    ["Payment", "method", "Valid - Credit Card",   "Credit Card",  "EP: valid method",   "Valid"],
    ["Payment", "method", "Valid - Debit Card",    "Debit Card",   "EP: valid method",   "Valid"],
    ["Payment", "method", "Valid - PayPal",        "PayPal",       "EP: valid method",   "Valid"],
    ["Payment", "method", "Valid - Bank Transfer", "Bank Transfer","EP: valid method",   "Valid"],
    ["Payment", "method", "Invalid - empty",       "",             "EP: empty",          "Invalid"],
    ["Payment", "method", "Invalid - unknown",     "Barter",       "EP: unknown method", "Invalid"],
    ["Payment", "method", "Invalid - numeric",     "123",          "EP: numeric",        "Invalid"],

    # isDiscounted (Boolean)
    ["Payment", "isDiscounted", "Valid - True (loyalty)",  "True",   "EP: loyal guest",  "Valid"],
    ["Payment", "isDiscounted", "Valid - False",           "False",  "EP: non-loyal",    "Valid"],
    ["Payment", "isDiscounted", "Invalid - string",        "yes",    "EP: non-boolean",  "Invalid"],
    ["Payment", "isDiscounted", "Invalid - numeric",       "1",      "EP: integer",      "Invalid"],
    ["Payment", "isDiscounted", "Invalid - empty",         "",       "EP: empty",        "Invalid"],
]

# ─────────────────────────────────────────────
# 6. CANCELLATION – numeric: refundAmount; non-numeric: cancellationDate
# ─────────────────────────────────────────────
bva_ref_low_b, bva_ref_low_a, bva_ref_low_ab = bva3(0, step=0.01)
bva_ref_high_b, bva_ref_high_a, bva_ref_high_ab = bva3(50000, step=0.01)

cancellation_data = [
    # cancellationDate
    ["Cancellation", "cancellationDate", "Valid - today",               "2025-06-01",       "EP: valid date",        "Valid"],
    ["Cancellation", "cancellationDate", "Valid - future",              "2025-12-31",       "EP: future date",       "Valid"],
    ["Cancellation", "cancellationDate", "Invalid - past",              "2019-01-01",       "EP: very old date",     "Invalid"],
    ["Cancellation", "cancellationDate", "Invalid - wrong format",      "01-06-2025",       "EP: wrong format",      "Invalid"],
    ["Cancellation", "cancellationDate", "Invalid - text",              "tomorrow",         "EP: text not date",     "Invalid"],
    ["Cancellation", "cancellationDate", "Invalid - empty",             "",                 "EP: empty",             "Invalid"],
    ["Cancellation", "cancellationDate", "BVA - Feb 28 (non-leap)",     "2025-02-28",       "BVA: end of Feb",       "Valid"],
    ["Cancellation", "cancellationDate", "BVA - Feb 29 (non-leap)",     "2025-02-29",       "BVA: invalid leap",     "Invalid"],
    ["Cancellation", "cancellationDate", "BVA - Feb 29 (leap year)",    "2024-02-29",       "BVA: valid leap",       "Valid"],

    # refundAmount
    ["Cancellation", "refundAmount", f"BVA - below 0 ({round(bva_ref_low_b,2)})", str(round(bva_ref_low_b,2)), "BVA: below min", "Invalid"],
    ["Cancellation", "refundAmount", f"BVA - at 0 ({bva_ref_low_a})",             str(bva_ref_low_a),          "BVA: at zero",   "Valid"],  # 0 = no refund
    ["Cancellation", "refundAmount", f"BVA - just above 0 ({round(bva_ref_low_ab,2)})", str(round(bva_ref_low_ab,2)), "BVA: above min", "Valid"],
    ["Cancellation", "refundAmount", "EP - partial refund (750.00)",    "750.00",            "EP: partial",           "Valid"],
    ["Cancellation", "refundAmount", "EP - full refund (1500.00)",      "1500.00",           "EP: full refund",       "Valid"],
    ["Cancellation", "refundAmount", f"BVA - below max ({round(bva_ref_high_b,2)})", str(round(bva_ref_high_b,2)), "BVA: below max", "Valid"],
    ["Cancellation", "refundAmount", f"BVA - at max ({bva_ref_high_a})", str(bva_ref_high_a), "BVA: at max",          "Valid"],
    ["Cancellation", "refundAmount", f"BVA - above max ({round(bva_ref_high_ab,2)})", str(round(bva_ref_high_ab,2)), "BVA: above max", "Invalid"],
    ["Cancellation", "refundAmount", "EP - negative",                   "-50.00",            "EP: negative",          "Invalid"],
    ["Cancellation", "refundAmount", "EP - string",                     "full",              "EP: non-numeric",       "Invalid"],
]

# ─────────────────────────────────────────────
# Write individual CSVs per class
# ─────────────────────────────────────────────
HEADER = ["Class", "Field", "Test Case Description", "Test Value", "Technique", "Valid/Invalid"]

datasets = {
    "User": user_data,
    "GuestProfile": guest_data,
    "Room": room_data,
    "Booking": booking_data,
    "Payment": payment_data,
    "Cancellation": cancellation_data,
}

for class_name, rows in datasets.items():
    path = os.path.join(OUTPUT_DIR, f"TestData_{class_name}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)
    print(f"[OK] {path}")

# ─────────────────────────────────────────────
# one combined CSV
# ─────────────────────────────────────────────
all_rows = []
for rows in datasets.values():
    all_rows.extend(rows)

combined_path = os.path.join(OUTPUT_DIR, "TestData_NaviComplex_ALL.csv")
with open(combined_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(HEADER)
    writer.writerows(all_rows)

print(f"\n[OK] Combined: {combined_path}")
print(f"Total test cases generated: {len(all_rows)}")

# Print summary
print("\n=== SUMMARY ===")
for class_name, rows in datasets.items():
    valid = sum(1 for r in rows if r[5] == "Valid")
    invalid = sum(1 for r in rows if r[5] == "Invalid")
    print(f"  {class_name:15s}: {len(rows):3d} total | {valid:2d} valid | {invalid:2d} invalid")