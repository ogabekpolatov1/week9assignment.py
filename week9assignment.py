def decode_packet(packet_string, required_fields):
    if packet_string[-1] != ";":
        return "Error: Invalid packet format."
    packet_string = packet_string[:-1].split("|")
    pairs = []
    missing = []
    result = []
    for item in packet_string:
        parts = item.split(":")
        pairs.append(parts)
    for field in required_fields:
        found = False
        for p in pairs:
            if p[0] == field:
                result.append(p[1])
                found = True
                break
        if not found:
            missing.append(field)
    if missing:
        return f"Error: Missing required fields: {missing}"
    return result


# Test Case 1: Valid packet with all required fields
packet1 = "ID:A45F|STATUS:OK|PAYLOAD:Data123|CHECKSUM:XYZ;"
required1 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet1, required1))

# Test Case 2: Valid packet but missing a required field
packet2 = "ID:B98C|STATUS:PENDING;"
required2 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet2, required2))

# Test Case 3: Packet with invalid format (missing semicolon)
packet3 = "ID:C12D|STATUS:ERROR"
required3 = ["ID"]
print(decode_packet(packet3, required3))

# Test Case 4: Valid packet, different order of fields
packet4 = "PAYLOAD:MoreData|STATUS:OK|ID:D45E;"
required4 = ["ID", "STATUS", "PAYLOAD"]
print(decode_packet(packet4, required4))