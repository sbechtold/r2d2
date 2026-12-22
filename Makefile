CXXFLAGS := -std=c++17 -Wall -Wextra -Werror
.PHONY: run test parts
run: motion.so
	python3 serve.py
motion.so: firmware/bridge.cpp firmware/controller/motion.h
	$(CXX) $(CXXFLAGS) -shared -fPIC $< -o $@
test: motion.so
	$(CXX) $(CXXFLAGS) tests/motion.cpp -o motion-test
	./motion-test
	python3 -m unittest discover -s tests
parts:
	mkdir -p build
	for name in bin sleeve dome; do openscad -o build/$$name.stl -D "part=\"$$name\"" mechanical/body.scad || exit 1; done
