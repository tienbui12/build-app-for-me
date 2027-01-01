// A minimal native PluginApi host for transport and teardown tests without a ROM.
#include <typeinfo>
#include "PluginApi.h"
#include "PluginMan.h"
#include <cstdlib>
#include <iostream>

class TestPluginApi final : public PluginApi {
public:
    bool registered = false;
    int GetVersion() override { return 2; }
    void AddWindow(UIWindow*) override {}
    bool RegisterPlugin(const char*, const char*, int) override { return false; }
    void AssertFundamentalSTL(size_t, size_t, size_t, size_t) override {}
    void* QueryInterface(const char*) override { return nullptr; }
    void* GetImGuiContext() override { return nullptr; }
    bool RegisterPlugin(const char* id, const char*, const char*, const char*, const char*) override {
        registered = std::string(id) == "mcp_server";
        return registered;
    }
};

TestPluginApi testApi;
PluginApi* g_pluginapi = &testApi;

int main(int argc, char** argv) {
    if (argc != 2 || setenv("CASIOEMU_PLUGINS_DIR", argv[1], 1) != 0)
        return 2;
    LoadPlugins();
    std::cout << g_PluginLoadLog << std::flush;
    if (!testApi.registered)
        return 3;
    std::cin.get();
    ShutdownPlugins();
    ShutdownPlugins(); // Teardown is safe when requested again at exit.
    return 0;
}
