all: zip

zip:
	rm -f human_sized_model.zip
	zip -r human_sized_model.zip human_sized_model -x "*.DS_Store" -x "__pycache__*" -x "*/__pycache__*"

clean:
	rm -f human_sized_model.zip
