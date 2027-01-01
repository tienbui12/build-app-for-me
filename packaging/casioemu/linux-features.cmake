# Native Linux features audited against upstream 5531a6e2.
if(NOT UNIX OR APPLE OR ANDROID OR CASIOEMU_WEB)
    message(FATAL_ERROR "This feature profile requires native Linux")
endif()
option(CASIOEMU_SINGLE_WINDOW "Embed debugger in the calculator window" OFF)
target_compile_definitions(CasioEmuMsvc PRIVATE CASIOEMU_ENABLE_KEYBOARD_KI_WRITE)
target_link_libraries(CasioEmuMsvc PRIVATE ${CMAKE_DL_LIBS})
if(NOT BUILD_MCP_PLUGIN)
    message(FATAL_ERROR "Full Linux profile requires the MCP debugger plugin")
endif()
if(CASIOEMU_SINGLE_WINDOW)
    target_compile_definitions(CasioEmuMsvc PRIVATE SINGLE_WINDOW)
endif()
get_target_property(casioemu_definitions CasioEmuMsvc COMPILE_DEFINITIONS)
if(NOT "CASIOEMU_HAS_LIBSECRET=1" IN_LIST casioemu_definitions)
    message(FATAL_ERROR "Full Linux profile requires libsecret")
endif()
foreach(format AVIF BMP GIF JPG JXL LBM PCX PNG PNM QOI SVG TGA TIF WEBP XCF XPM XV)
    if(NOT SDL2IMAGE_${format})
        message(FATAL_ERROR "Image format ${format} unexpectedly disabled")
    endif()
endforeach()
add_subdirectory(lua_config_convert)
add_executable(casioemu-rompacker
    RomPacker/RomPacker.cpp
    CasioEmuMsvc/src/ModelConfig.cpp
    CasioEmuMsvc/src/SvgBoardModelLoader.cpp
    CasioEmuMsvc/src/ModelResourceStore.cpp
    CasioEmuMsvc/third_party/tinyxml2/tinyxml2.cpp
)
target_include_directories(casioemu-rompacker PRIVATE
    CasioEmuMsvc/src CasioEmuMsvc/src/Ext CasioEmuMsvc/src/Containers CasioEmuMsvc/third_party)
target_compile_features(casioemu-rompacker PRIVATE cxx_std_20)
target_link_libraries(casioemu-rompacker PRIVATE SDL2::SDL2 SDL2_image::SDL2_image-static)
enable_testing()
add_executable(casioemu-feature-check linux-feature-check.cpp)
target_link_libraries(casioemu-feature-check PRIVATE SDL2::SDL2 SDL2_image::SDL2_image-static)
target_include_directories(casioemu-feature-check PRIVATE CasioEmuMsvc/src CasioEmuMsvc/src/Peripheral)
target_compile_features(casioemu-feature-check PRIVATE cxx_std_20)
add_test(NAME linux-feature-check COMMAND casioemu-feature-check)
find_package(Python3 REQUIRED COMPONENTS Interpreter)
add_executable(casioemu-mcp-test-host linux-mcp-host.cpp CasioEmuMsvc/src/Plugin/PluginMan.cpp)
target_compile_definitions(casioemu-mcp-test-host PRIVATE CASIOEMU_PLUGIN_API CASIOEMU_HEADLESS_PLUGIN)
target_include_directories(casioemu-mcp-test-host PRIVATE CasioEmuMsvc/src CasioEmuMsvc/src/Plugin)
target_compile_features(casioemu-mcp-test-host PRIVATE cxx_std_20)
target_link_libraries(casioemu-mcp-test-host PRIVATE SDL2::SDL2 ${CMAKE_DL_LIBS})
add_dependencies(casioemu-mcp-test-host CasioEmuMsvcMcpPlugin)
add_test(NAME linux-mcp-lifecycle
    COMMAND ${Python3_EXECUTABLE} ${CMAKE_SOURCE_DIR}/test-mcp.py
        --lifecycle-host $<TARGET_FILE:casioemu-mcp-test-host>
        --plugin-dir $<TARGET_FILE_DIR:CasioEmuMsvcMcpPlugin>
        --log ${CMAKE_BINARY_DIR}/mcp-lifecycle.log)
set_tests_properties(linux-mcp-lifecycle PROPERTIES TIMEOUT 60)
