#!/bin/bash
sort <input | uniq -c | sort -n | tail -n3 | awk '{print $2}' | paste -sd\* | bc
sort <input | uniq -c | sort -n | head -n3 | awk '{print $2}' | paste -sd\* | bc
