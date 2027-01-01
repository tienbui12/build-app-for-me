-- A blank, paused CI fixture. It contains no calculator firmware.
emu:model {
    model_name = "CI synthetic debugger fixture",
    hardware_id = 5,
    real_hardware = 1,
    csr_mask = 15,
    interface_image_path = "interface.png",
    rom_path = "rom.bin",
    rsd_interface = {0, 0, 320, 640, 0, 0},
    rsd_pixel = {0, 0, 1, 1, 32, 32},
    ink_colour = {30, 52, 90},
    button_map = {}
}
