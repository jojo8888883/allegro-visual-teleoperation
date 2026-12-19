/*
 * Offline reader for Allegro Hand V4 finger position responses.
 * No CAN device or ROS dependency. Input format is documented in docs/protocol.md.
 * Written for this archive, based on the manufacturer's Windows V4 protocol.
 */
#include <array>
#include <cmath>
#include <cstdint>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>

namespace {
unsigned parse(const std::string& field, int base, unsigned max) {
    if (field.empty() || field[0] == '-' || field[0] == '+')
        throw std::invalid_argument("invalid unsigned integer");
    std::size_t used = 0;
    auto value = std::stoul(field, &used, base);
    if (used != field.size() || value > max) throw std::invalid_argument("out of range");
    return static_cast<unsigned>(value);
}

struct Capture {
    // One explicitly delimited sample per input file. Never infer frame
    // boundaries from a live stream, and never mix two hands.
    int hand = -1;
    std::array<bool, 4> present{};
    std::array<double, 16> radians{};

    void read(const std::string& line) {
        std::istringstream in(line);
        std::string f;
        if (!(in >> f)) return;
        const unsigned id = parse(f, 16, 0x7ff);
        const unsigned message = id >> 2;
        if (message < 0x20 || message > 0x23)
            throw std::invalid_argument("expected a V4 pose response");
        const unsigned finger = message - 0x20;
        if (present[finger]) throw std::invalid_argument("duplicate finger");
        if (hand < 0) hand = static_cast<int>(id & 3u);
        if (static_cast<int>(id & 3u) != hand)
            throw std::invalid_argument("mixed hand IDs");
        std::array<unsigned, 8> bytes{};
        for (unsigned& b : bytes) {
            if (!(in >> f) || f.size() != 2) throw std::invalid_argument("expected eight hex bytes");
            b = parse(f, 16, 255);
        }
        if (in >> f) throw std::invalid_argument("extra fields");
        for (unsigned joint = 0; joint < 4; ++joint) {
            int raw = static_cast<int>(bytes[2*joint] + 256 * bytes[2*joint+1]);
            if (raw >= 32768) raw -= 65536;
            radians[4*finger+joint] = raw * (333.3 / 65536.0) * std::acos(-1.0) / 180.0;
        }
        present[finger] = true;
    }
};
}

int main() {
    Capture c;
    int line_no = 0;
    std::string line;
    try {
        while (std::getline(std::cin, line)) {
            ++line_no;
            c.read(line.substr(0, line.find('#')));
        }
        for (bool v : c.present) if (!v) throw std::invalid_argument("incomplete pose");
    } catch (const std::exception& e) {
        std::cerr << "line " << line_no << ": " << e.what() << '\n';
        return 1;
    }
    std::cout << "hand,slot,rad\n" << std::fixed << std::setprecision(9);
    for (unsigned j = 0; j < c.radians.size(); ++j)
        std::cout << c.hand << ',' << j << ',' << c.radians[j] << '\n';
}
