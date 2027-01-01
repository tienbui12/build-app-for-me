#include <SDL.h>
#include <SDL_image.h>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include "Peripheral/SD/FakeSdCard.h"

static void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

struct TestSpi : ISpiProvider {
    std::function<void(uint8_t)> recv;
    std::vector<uint8_t> sent;
    void SetRecvHandler(std::function<void(uint8_t)> handler) override { recv = handler; }
    void Send(uint8_t byte) override { sent.push_back(byte); }
    void command(uint8_t cmd, uint32_t address) {
        sent.clear();
        for (auto byte : {uint8_t(0x40 | cmd), uint8_t(address >> 24),
                          uint8_t(address >> 16), uint8_t(address >> 8), uint8_t(address), uint8_t(0x95)})
            recv(byte);
    }
};

int main(int argc, char** argv) {
    try {
        const int flags = IMG_INIT_PNG | IMG_INIT_JPG | IMG_INIT_TIF | IMG_INIT_WEBP | IMG_INIT_JXL | IMG_INIT_AVIF;
        require((IMG_Init(flags) & flags) == flags, IMG_GetError());
        std::cout << "Image codecs: PNG JPEG TIFF WebP JPEG-XL AVIF initialized\n";
        for (int i = 1; i < argc; ++i) {
            SDL_Surface* image = IMG_Load(argv[i]);
            require(image != nullptr, IMG_GetError());
            SDL_FreeSurface(image);
            std::cout << "Decoded: " << argv[i] << '\n';
        }
        {
            std::ofstream image("sdcard.img", std::ios::binary);
            std::vector<char> data(1024 * 1024, char(0xff));
            image.write(data.data(), data.size());
        }
        TestSpi spi;
        {
            FakeSdCard card(&spi);
            spi.command(24, 1);
            require(spi.sent == std::vector<uint8_t>{0}, "SD write command rejected");
            spi.recv(0xfe);
            for (int i = 0; i < 512; ++i) spi.recv(uint8_t(i));
            require(spi.sent.back() == 5, "SD write data rejected");
            spi.command(17, 1);
            require(spi.sent.size() == 516 && spi.sent[1] == 0xfe, "SD read failed");
            for (int i = 0; i < 512; ++i) require(spi.sent[i + 2] == uint8_t(i), "SD data mismatch");
            spi.command(17, 0x80000000);
            require(spi.sent == std::vector<uint8_t>{4}, "SD invalid block accepted");
        }
        require(!spi.recv, "SD callback outlives card");
        std::filesystem::remove("sdcard.img");
        IMG_Quit();
        std::cout << "SD SPI: write/read/bounds/lifetime passed\n";
        return 0;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
