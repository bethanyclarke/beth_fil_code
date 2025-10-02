// util.hpp

// =============================================================================
// Include guard
#ifndef MY_UTIL_HEADER_INCLUDED
#define MY_UTIL_HEADER_INCLUDED

// =============================================================================
// Forward declared dependencies

// =============================================================================
// Included dependencies
#include <chrono>
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <unordered_map>
#include "../../config.hpp"
#include "globals.hpp"



std::unordered_map<std::string, std::unordered_map<std::string, std::string>> parseINI(const std::string& filename);

std::string data_from_ini(std::string section, std::string variable);

#endif // MY_UTIL_HEADER_INCLUDED