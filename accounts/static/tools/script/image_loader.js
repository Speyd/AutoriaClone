const dropZone = document.getElementById('drop-zone');
const imageInput = document.getElementById('image-input');
const uploadText = document.getElementById('upload-text');
const previewContainer = document.getElementById('preview-container');
const previewImage = document.getElementById('preview-image');
const removeBtn = document.getElementById('remove-image');


dropZone.addEventListener('click', function(e){

    if(e.target !== removeBtn){
        imageInput.click();
    }

});


dropZone.addEventListener('dragover', function(e){
    e.preventDefault();
});


dropZone.addEventListener('drop', function(e){

    e.preventDefault();

    const files = e.dataTransfer.files;

    if(files.length){

        imageInput.files = files;

        showPreview(files[0]);

    }

});


imageInput.addEventListener('change', function(){

    if(this.files.length){
        showPreview(this.files[0]);
    }

});


removeBtn.addEventListener('click', function(e){

    e.stopPropagation();

    imageInput.value="";

    previewImage.src="";

    previewContainer.style.display="none";

    uploadText.style.display="inline";

});


function showPreview(file){

    if(!file.type.startsWith("image/")) return;

    const reader = new FileReader();

    reader.onload = function(e){

        previewImage.src = e.target.result;

        uploadText.style.display="none";

        previewContainer.style.display="block";

    }

    reader.readAsDataURL(file);

}