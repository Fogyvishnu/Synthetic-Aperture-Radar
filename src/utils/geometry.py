def calculate_sar_resolution(bandwidth, antenna_length, wavelength, range_distance):
    """Calculate theoritical SAR resolution"""
    range_res = 3e8 / (2 * bandwidth) # c/(2*BW)
    azimuth_res = antenna_length / 2 # d/2 for SAR
    return range_res, azimuth_res

# Test it
if __name__ == "__main__":
    bw = 2e9  
    antenna_len = 0.003  
    wavelength = 0.0039  
    range_dist = 2.0  #

    range_resolution, azimuth_resolution = calculate_sar_resolution(bw, antenna_len, wavelength, range_dist)
    print(f"Range Resolution: {range_resolution} m")
    print(f"Azimuth Resolution: {azimuth_resolution} m")